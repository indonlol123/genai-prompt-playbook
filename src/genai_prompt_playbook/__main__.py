"""Antarmuka baris perintah GenAI Prompt Playbook."""

import argparse
import sys

from .prompt import PromptSpec, susun_prompt
from .template import TEMPLATE, ambil_template


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="genai-prompt-playbook")
    sub = parser.add_subparsers(dest="perintah", required=True)

    buat = sub.add_parser("buat", help="susun prompt dari spesifikasi tugas")
    buat.add_argument("--tugas", required=True)
    buat.add_argument("--peran", default="")
    buat.add_argument("--konteks", default="")
    buat.add_argument("--batasan", action="append", default=[])
    buat.add_argument("--format", default="")
    buat.add_argument("--selesai", action="append", default=[])

    sub.add_parser("template", help="daftar template siap pakai")

    pakai = sub.add_parser("pakai", help="pakai template dengan isi tertentu")
    pakai.add_argument("nama")
    pakai.add_argument("--isi", required=True)

    args = parser.parse_args(argv)

    if args.perintah == "template":
        for nama in sorted(TEMPLATE):
            print(nama)
        return 0

    if args.perintah == "pakai":
        try:
            spec = ambil_template(args.nama)
        except KeyError as exc:
            print(exc.args[0], file=sys.stderr)
            return 1
        spec = PromptSpec(
            tugas=spec.tugas.format(isi=args.isi),
            peran=spec.peran,
            konteks=spec.konteks,
            batasan=list(spec.batasan),
            format_keluaran=spec.format_keluaran,
            kriteria_selesai=list(spec.kriteria_selesai),
        )
        print(susun_prompt(spec))
        return 0

    spec = PromptSpec(
        tugas=args.tugas,
        peran=args.peran,
        konteks=args.konteks,
        batasan=args.batasan,
        format_keluaran=args.format,
        kriteria_selesai=args.selesai,
    )
    masalah = spec.validasi()
    for item in masalah:
        print(f"peringatan: {item}", file=sys.stderr)
    print(susun_prompt(spec))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
