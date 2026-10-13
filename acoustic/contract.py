"""The D-01 ingest contract, in one place, parameterised on (sample_rate, seconds).

**Why this module exists.** The contract was defined in notebook 02 and, when
notebook 03 needed it at four other sample rates, copied there — a notebook
cannot import another notebook's cells. Two copies of windowing logic that must
stay in step is the setup for a silent divergence, and this project already has
C-06, C-07 and C-10 on record as what happens when two places describe one rule.

Both notebooks now import from here, so there is one definition.

**The contract.** For a target `(sr, sec)`:

    decode -> sr -> mono -> remove DC -> window to exactly round(sr*sec)
           -> normalise to RMS 0.05

`sr` and `sec` are parameters rather than constants because `config.yaml`
declares six backbones wanting five different shapes (D-34). The guarantee is
unchanged in kind at every one of them: exactly the target length at exactly
the target level, so duration and level carry zero information — which is what
closed F-25 and F-19 by construction rather than by measurement.

**Order is load-bearing.** DC removal precedes normalisation so the latter sees
a centred signal, and normalisation runs *last* — after windowing and padding.
C-17 is what happens otherwise: `adapt()` padded after notebook 02 had
normalised, diluting RMS to 0.0274 for CLAP against 0.0500 for YAMNet, a level
difference that varied *between* backbones where the guarantee is zero variance.
"""
from __future__ import annotations

import warnings

import numpy as np

TARGET_RMS = 0.05          # F-19 / D-16 — the same value at every rate
CROSSFADE_SEC = 0.002      # 2 ms, not 10 — see window_at
DEFAULT_SEED = 7


# --------------------------------------------------------------------------
# primitives
# --------------------------------------------------------------------------
def remove_dc(y: np.ndarray) -> np.ndarray:
    """Subtract the mean.

    A constant offset is a trace of the recording chain, and it predicted class
    at +9.5% before D-01 removed it. Called twice in `prepare`: once before
    windowing, once after, because an MP3 encoder *adds* an offset and
    `normalise_rms` scales without recentring, so an offset survives it.
    """
    return (y - float(np.mean(y))).astype(np.float32)


def normalise_rms(y: np.ndarray, target: float = TARGET_RMS) -> np.ndarray:
    """Scale to a fixed RMS.

    Near-silent clips are returned untouched: dividing by a near-zero RMS
    explodes the noise floor, which is F-19.
    """
    rms = float(np.sqrt(np.mean(y ** 2)))
    if rms <= 1e-9:
        return y.astype(np.float32)
    return (y * (target / rms)).astype(np.float32)


def band_limit(y: np.ndarray, sr: int, cutoff_hz: int = 4000) -> np.ndarray:
    """Low-pass, for modelling distance. D-02: *recommended, not required* —
    the bandwidth probe measured only +1.5% lift, so this does not close a
    confound. Defined here; applied in the training loader, never in the cache.
    """
    import scipy.signal as sps
    nyq = sr / 2.0
    if cutoff_hz >= nyq:
        return y.astype(np.float32)
    b, a = sps.butter(8, cutoff_hz / nyq, btype="low")
    return sps.lfilter(b, a, y).astype(np.float32)


# --------------------------------------------------------------------------
# windowing
# --------------------------------------------------------------------------
def window_at(y: np.ndarray, n_out: int, sr: int, ambience_pool=None,
              rng=None, centre: float | None = None) -> np.ndarray:
    """Return exactly `n_out` samples. Closes F-25 by construction.

    centre : seconds into `y` to centre on, when an onset is known.
    ambience_pool : clips to pad from instead of silence (F-18). Must already
        be decoded at `sr`, and must come from the **train split only** — D-32:
        268 of 915 candidate background clips sit in calib or test, and reading
        raw folders rather than manifest rows is how held-out audio reaches
        training unseen by any assertion.

    Every randomisation below closes a measured leak. Padding with silence put
    `silence_ratio` at +22.7%; a constant bed gain makes the event-to-bed ratio
    itself predictable; an always-centred event makes position a feature; a
    hard splice leaves a detectable discontinuity; always exactly one event
    makes count a feature.
    """
    rng = rng if rng is not None else np.random.default_rng(DEFAULT_SEED)
    n_out = int(n_out)

    if len(y) >= n_out:
        if centre is not None:
            start = int(centre * sr) - n_out // 2
            start = max(0, min(start, len(y) - n_out))
        else:
            start = (int(rng.integers(0, len(y) - n_out + 1))
                     if len(y) > n_out else 0)
        return y[start:start + n_out].astype(np.float32)

    pad_total = n_out - len(y)
    if ambience_pool is None or not len(ambience_pool):
        # Zeros. Acceptable ONLY because the pad is identical for every clip
        # in every class and therefore carries no class information (D-28) --
        # F-18 was a leak because padding was *differential*, 78.5% gunshot.
        # It is still a handicap, so prefer a pool wherever one exists.
        left = pad_total // 2
        return np.pad(y, (left, pad_total - left)).astype(np.float32)

    bed = ambience_pool[int(rng.integers(0, len(ambience_pool)))]
    if len(bed) < n_out:
        bed = np.tile(bed, int(np.ceil(n_out / len(bed))))[:n_out]
    else:
        s = int(rng.integers(0, len(bed) - n_out + 1))
        bed = bed[s:s + n_out]
    out = bed.astype(np.float32).copy() * float(rng.uniform(0.2, 0.8))

    # 2 ms, NOT 10 ms. A gunshot reaches peak in about 1 ms and that attack is
    # its most identifying feature; a 10 ms ramp is ten times longer than the
    # thing it smooths. And since only one source is short enough to need
    # padding, a long ramp would blunt ONE gunshot source while leaving the
    # others sharp — a new confound traded for the old one (F-32).
    ramp = min(int(CROSSFADE_SEC * sr), max(1, len(y) // 8))
    ev = y.astype(np.float32).copy()
    if ramp > 1:
        fade = np.linspace(0.0, 1.0, ramp, dtype=np.float32)
        ev[:ramp] *= fade
        ev[-ramp:] *= fade[::-1]

    left = int(rng.integers(0, pad_total + 1))
    out[left:left + len(ev)] += ev              # MIX, not replace

    # real gunfire often comes in bursts, so sometimes a second event
    if rng.random() < 0.25 and pad_total > len(ev):
        gap = int(rng.integers(len(ev) // 2, max(len(ev) + 1, pad_total)))
        if left + gap + len(ev) <= n_out:
            out[left + gap:left + gap + len(ev)] += ev * float(
                rng.uniform(0.5, 1.0))
    return out.astype(np.float32)


# --------------------------------------------------------------------------
# decode + full contract
# --------------------------------------------------------------------------
def load_mono(path, sr: int, offset: float = 0.0, duration=None) -> np.ndarray:
    """Decode -> resample -> mono.

    `sr` is a parameter, not a constant: upsampling a 16 kHz clip to meet a
    48 kHz backbone raises the Nyquist ceiling without adding content beneath
    it, leaving the band above 8 kHz empty (F-36). Asking for the rate at
    decode time reads real spectrum from the file instead.
    """
    import librosa
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")      # audioread deprecation noise
        y, _ = librosa.load(str(path), sr=int(sr), mono=True,
                            offset=offset, duration=duration)
    return y.astype(np.float32)


def n_samples(sr: int, sec: float) -> int:
    """The exact window length for a target shape."""
    return int(round(float(sr) * float(sec)))


def prepare(path, sr: int, sec: float, centre: float | None = None,
            ambience_pool=None, rng=None, read_pad: float | None = None
            ) -> np.ndarray:
    """One clip, from source, contract applied at `(sr, sec)`.

    Reads a window wider than needed (`read_pad`, default `sec`) so the
    windowing step has room to centre on `centre` without clamping. Seeking to
    the onset matters: reading the first 30 s and asking for a window at minute
    45 clamps every late event to the same window, which made 182 Rodopi clips
    byte-identical before `offset` was honoured.
    """
    rng = rng if rng is not None else np.random.default_rng(DEFAULT_SEED)
    n_out = n_samples(sr, sec)
    pad = float(sec) if read_pad is None else float(read_pad)

    offset = 0.0
    rel_centre = None
    if centre is not None and np.isfinite(centre):
        offset = max(0.0, float(centre) - pad / 2.0)
        rel_centre = float(centre) - offset

    y = load_mono(path, sr, offset=offset, duration=pad + float(sec))
    y = remove_dc(y)
    y = window_at(y, n_out, sr, ambience_pool=ambience_pool, rng=rng,
                  centre=rel_centre)
    y = remove_dc(y)                 # windowing can shift the mean
    return normalise_rms(y)          # LAST, so the guarantee holds on output


def assert_contract(y: np.ndarray, sr: int, sec: float,
                    allow_zero_frac: float = 0.01) -> None:
    """Raise unless `y` satisfies the contract. Cheap enough to call per batch."""
    n_out = n_samples(sr, sec)
    if len(y) != n_out:
        raise AssertionError(f"length {len(y)} != {n_out} ({sr} Hz, {sec} s)")
    if not np.isfinite(y).all():
        raise AssertionError("non-finite samples")
    rms = float(np.sqrt(np.mean(y ** 2)))
    if rms > 1e-9 and abs(rms - TARGET_RMS) > 1e-4:
        raise AssertionError(f"rms {rms:.6f} != {TARGET_RMS} (C-17)")
    dc = abs(float(np.mean(y)))
    if dc > 1e-3:
        raise AssertionError(f"dc {dc:.6f} not removed")
    zf = float((y == 0.0).mean())
    if zf > allow_zero_frac:
        raise AssertionError(
            f"{zf:.1%} exact silence — padding is zeros, not ambience (F-37)")
