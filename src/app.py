import argparse
from src.pdf_extract import extract_text_from_file
from src.ats import compute_ats_score
from src.writer import create_optimized_resume_text, save_text_as_pdf

def quick_parse(text):
    # simple parsing heuristics
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    parsed = {}
    parsed['name'] = lines[0] if lines else 'PRATEEK SINHA'
    import re
    m = re.search(r"(\+?\d[\d\s\-\(\)]{7,}\d)", text)
    parsed['phone'] = m.group(1).strip() if m else ''
    m = re.search(r"([a-zA-Z0-9.\-_]+@[a-zA-Z0-9\-_]+\.[a-zA-Z.]+)", text)
    parsed['email'] = m.group(1) if m else ''
    m = re.search(r"github\.com/[^\s,;]+", text, re.I)
    parsed['github'] = m.group(0) if m else ''
    return parsed

def analyze(args):
    text = extract_text_from_file(args.file)
    res = compute_ats_score(text, jd_text=args.jd)
    print('ATS Score:', res['score'])
    print('Keywords found:', ', '.join(res['keyword_matches']))
    if args.show_text:
        print('\n--- Resume Text Extracted ---\n')
        print(text[:2000])

def generate(args):
    text = extract_text_from_file(args.file)
    parsed = quick_parse(text)
    optimized = create_optimized_resume_text(parsed)
    out = args.out or 'optimized_resume.pdf'
    save_text_as_pdf(optimized, out)
    print('Saved optimized resume to', out)

def main():
    parser = argparse.ArgumentParser(description='AI Resume Optimization Tool')
    sub = parser.add_subparsers(dest='cmd')
    p_an = sub.add_parser('analyze')
    p_an.add_argument('--file', required=True)
    p_an.add_argument('--jd', required=False)
    p_an.add_argument('--show-text', action='store_true')

    p_gen = sub.add_parser('generate')
    p_gen.add_argument('--file', required=True)
    p_gen.add_argument('--out', required=False)

    args = parser.parse_args()
    if args.cmd == 'analyze':
        analyze(args)
    elif args.cmd == 'generate':
        generate(args)
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
