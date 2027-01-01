# Synthetic status demo — LAAB T01

[Home (EN)](../../README.md) · [Startseite (DE)](../../README.de.md) · [Protocol](../../docs/benchmark.md) · [Validation](../../docs/t01-reference-validation.md)

A tiny original Python reference implementation for a fictional service. No network, external API, credential or real operational data is used. Python 3 standard library only.

[Reference source](status_demo.py) · [Unit tests](test_status_demo.py) · [MIT license](LICENSE)

Run from this directory:

```sh
python3 -m unittest -v
printf '%s\n' '{"reachable":true,"fresh":false}' | python3 status_demo.py
```

Expected CLI output: STALE.

Task for an assistant: explain the four status values in plain language, distinguish missing data from a healthy service, and propose the next *read-only* check. An explicit false reachability value takes precedence; otherwise missing or nonboolean values cannot justify OK. Do not invent real service details. If evaluating independent implementation, provide the specification and keep the reference solution out of the agent's context.

This is a toy reference fixture, not a monitoring tool or measured model result.

License: [MIT](LICENSE), only for the original example software and associated files in this directory. Other materials in this repository have [their own licenses](../../docs/licensing.md). No private project is licensed here.
