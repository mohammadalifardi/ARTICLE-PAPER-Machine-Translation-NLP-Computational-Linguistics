
import sacrebleu


def evaluate_translation(reference, candidate):
    reference = reference.strip()
    candidate = candidate.strip()

    if not reference or not candidate:
        raise ValueError(
            "Both reference and candidate texts are required."
        )

    bleu = sacrebleu.sentence_bleu(
        candidate,
        [reference],
    )

    chrf = sacrebleu.sentence_chrf(
        candidate,
        [reference],
    )

    return {
        "bleu": bleu.score,
        "chrf": chrf.score,
    }
