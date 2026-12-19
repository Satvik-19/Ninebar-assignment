"""Generate a blank human citation-support review sheet from official results."""
import argparse
import json
from pathlib import Path
import random


def make_sheet(report):
    rows=report['rows']
    answers=sorted((row,x['question_id']) for row,data in rows.items() for x in data['questions'] if x['answerable'])
    unanswerable=sorted((row,x['question_id']) for row,data in rows.items() for x in data['questions'] if not x['answerable'])
    sampled=sorted(random.Random(20261219).sample(answers,min(15,len(answers))))
    selected=unanswerable+sampled
    lines=['# Human citation-support review','','No judgments are prefilled.',
           f"Split: {report['split']}; seed: 20261219; unanswerable answers: {len(unanswerable)}; sampled answerable answers: {len(sampled)}.",
           'Selected row/question pairs: '+', '.join(row+'/'+qid for row,qid in selected),'']
    for row,data in rows.items():
        by_id={x['question_id']:x for x in data['questions']}
        for selected_row,qid in selected:
            if selected_row!=row:continue
            q=by_id[qid];response=q['response']
            lines += [f'## {row} — {qid}','',f"Question: {q['question']}",
                      'History: '+json.dumps(q.get('history',[]),ensure_ascii=False),
                      f"Retrieval query: {q['query']}",f"Outcome: {response['outcome']}",f"Answer: {response['answer']}",'', 'Cited passages:']
            by_chunk={x['chunk_id']:x for x in q['retrieved']}
            if not response['citations']:lines.append('- None')
            for c in response['citations']:
                source=by_chunk[c['chunk_id']]
                lines += ['',f"### {c['marker']} {c['chunk_id']} — {c['url']}",'','```text',source['text'],'```']
            lines += ['', '- Relevance: [ ]', '- Claim support (full / partial / unsupported / contradicted / uncertain): [ ]',
                      '- Citation coverage and completeness: [ ]', '- Abstention or partial justified: [ ]',
                      '- Qualifications and notes: [ ]','']
    return '\n'.join(lines)+'\n'


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('reports',nargs='+');parser.add_argument('--output',required=True)
    args=parser.parse_args();path=Path(args.output)
    if path.exists():parser.error('Output exists; choose a new path')
    reports=[json.loads(Path(name).read_text(encoding='utf8')) for name in args.reports]
    report={'split':'+'.join(r['split'] for r in reports),'rows':{}}
    expected=set(reports[0]['rows'])
    if any(set(r['rows'])!=expected for r in reports):parser.error('All reports must contain the same rows')
    for row in sorted(expected):
        questions=[q for r in reports for q in r['rows'][row]['questions']]
        if len({q['question_id'] for q in questions})!=len(questions):parser.error('Duplicate question IDs across reports')
        report['rows'][row]={'questions':questions}
    path.write_text(make_sheet(report),encoding='utf8')
    print('Blank human review sheet prepared:',path)


if __name__=='__main__':main()
