from flask import Flask
app = Flask(__name__)
@app.route('/greet')
def greet():
    return 'Hello from Flask0!'
@app.route('/post/<int:post_id>')
def show_post(post_id):
    return 'Post %d' % post_id
if __name__ == '__main__':
    app.run(debug=True)