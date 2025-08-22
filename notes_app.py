from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)
notes = []  # In-memory list for notes


@app.route('/')
def index():
    return render_template('index.html', notes=notes)


@app.route('/add', methods=['POST'])
def add_note():
    title = request.form['title']
    content = request.form['content']
    notes.append({'title': title, 'content': content})
    return redirect(url_for('index'))


@app.route('/edit/<int:index>', methods=['GET', 'POST'])
def edit_note(index):
    if request.method == 'POST':
        notes[index]['title'] = request.form['title']
        notes[index]['content'] = request.form['content']
        return redirect(url_for('index'))
    return render_template('edit.html', note=notes[index], index=index)


@app.route('/delete/<int:index>')
def delete_note(index):
    notes.pop(index)
    return redirect(url_for('index'))


if __name__ == '__main__':
    app.run(debug=True)
