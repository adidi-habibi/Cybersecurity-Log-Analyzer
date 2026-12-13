import csv, io
from pathlib import Path
from flask import Flask, render_template, request, Response
from analyzer import analyze
app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 1024*1024
SAMPLE = Path(__file__).parent / 'sample_logs' / 'demo.log'
@app.route('/', methods=['GET','POST'])
def index():
    text = SAMPLE.read_text() if request.method == 'GET' else request.form.get('logs','')
    if request.method == 'POST' and request.files.get('file'):
        text = request.files['file'].read().decode('utf-8', errors='replace')
    events, rejected = analyze(text)
    if request.form.get('export') == '1':
        out = io.StringIO(); writer = csv.writer(out)
        writer.writerow(['Time','Action','User','IP','Severity','Alert'])
        for e in events:
            values = [str(e[k]) for k in ('time','action','user','ip','severity','alert')]
            writer.writerow(["'"+v if v.startswith(('=','+','-','@','\t','\r','\n')) else v for v in values])
        return Response(out.getvalue(), mimetype='text/csv', headers={'Content-Disposition':'attachment; filename=security-report.csv'})
    return render_template('dashboard.html', events=events, rejected=rejected, logs=text, failed=sum(e['action']=='FAIL' for e in events), high=sum(e['severity']=='High' for e in events), ips=len({e['ip'] for e in events if e['severity']=='High'}))
if __name__ == '__main__': app.run()
