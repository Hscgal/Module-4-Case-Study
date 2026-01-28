from flask import Flask, request

app = Flask(__name__)
from flask_sqlalchemy import SQLAlchemy


app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'

db = SQLAlchemy(app)



class Books(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    book_name = db.Column(db.String(120), unique=True, nullable=False)
    author = db.Column(db.String(80))
    publisher = db.Column(db.String(100))

    def __repr__(self):
        return f'{self.book_name} - {self.author} - {self.publisher}'


@app.route('/')
def index():
    return 'Hello!'

@app.route('/books')
def get_books():
    books = Books.query.all()
    output = []
    for book in books:
        book_data = {'Title': book.book_name, 'Author': book.author, 'Publisher': book.publisher}
        output.append(book_data)
    return {"books": output}

@app.route('/books/<id>')
def get_book(id):
    book = Books.query.get_or_404(id)
    return {"Title": book.book_name, "Author": book.author, "Publisher": book.publisher}

@app.route('/books', methods=['POST'])
def add_book():
    book = Books(book_name=request.json['Title'], author=request.json['Author'], publisher=request.json['Publisher'])
    db.session.add(book)
    db.session.commit()
    return {'id': book.id}

@app.route('/books/<id>', methods=['DELETE'])
def delete_book(id):
    book = Books.query.get(id)
    if book is None:
        return {"Error":"ID Not Found"}
    db.session.delete(book)
    db.session.commit()
    return {"Message": "Deleted instructed ID"} 
    