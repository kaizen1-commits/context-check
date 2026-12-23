# Context Check

A command-line tool that tells a business whether a document will fit into an AI model, and roughly what it would cost to process.

## The problem

Before a business uses AI on its contracts, policies or reports, it needs two answers:

1. Will this document fit into an AI model?
2. Roughly what will it cost?

Context Check answers both without calling an AI model.

## Example

```text
$ python main.py
File or web address to check: sample.txt
Characters: 2,476
Words: 416
Estimated tokens: 619
Estimated cost: $0.001857
Small (8K): fits
Standard (128K): fits
Large (200K): fits
Extra-large (1M): fits
Saved report.json
```

## Setup

You need Python 3.12 or newer, and Git.

```bash
git clone https://github.com/kaizen1-commits/context-check.git
cd context-check
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

On Mac or Linux, use `python3 -m venv venv` and `source venv/bin/activate` instead.

## Usage

```bash
python main.py
```

Type the name of a text file, such as `sample.txt`, or paste a web address that starts with `http`. The results are shown on screen and saved to `report.json`, so other programs can use them.

## How it works

- Reads a local text file, or downloads one from the web
- Estimates tokens at about 4 characters per token
- Checks the total against four context window sizes
- Shows a clear message if a file is missing or a download fails

## Limitations

- The token count is an estimate, and other languages often use more tokens than English
- The price ($3 per million tokens) and the four sizes are examples, not real model figures
- It only reads plain text, not PDF or Word files

## Next steps

- Send the document to an AI model and get a summary
- Support PDF and Word files