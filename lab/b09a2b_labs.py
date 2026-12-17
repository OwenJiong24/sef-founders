"""L45-02: harmless local values, scope and interpretation. No networking."""
import sqlite3, html, sys
from html.parser import HTMLParser
from contextlib import closing

class Markup(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.tags, self.data = [], []
    def handle_starttag(self, tag, attrs): self.tags.append(tag)
    def handle_data(self, data): self.data.append(data)

def lab():
    title = "Maker's Bowl"
    with closing(sqlite3.connect(':memory:')) as db:
        db.execute('CREATE TABLE products (shop TEXT, title TEXT)')
        db.executemany('INSERT INTO products VALUES (?, ?)', [('A',title),('B',title)])
        # Demonstrates ordinary punctuation breaking a deliberately incorrect local query.
        try:
            db.execute("SELECT title FROM products WHERE title = '" + title + "'").fetchall()
        except sqlite3.OperationalError:
            bad = 'syntax_error'
        else:
            bad = 'unexpected_success'
        bound = db.execute('SELECT shop FROM products WHERE title = ? ORDER BY shop',(title,)).fetchall()
        scoped = db.execute('SELECT shop FROM products WHERE title = ? AND shop = ?',(title,'A')).fetchall()
        assert bad == 'syntax_error' and bound == [('A',),('B',)] and scoped == [('A',)]
    value = '<b>linen</b>'
    raw, escaped = Markup(), Markup()
    raw.feed(value); escaped.feed(html.escape(value)); raw.close(); escaped.close()
    assert raw.tags == ['b'] and escaped.tags == [] and ''.join(escaped.data) == value
    # Synthetic booleans: not an implementation of CSRF protection.
    requests = [(True, False), (True, True), (False, True)]
    identity_only = sum(identity for identity, intent in requests)
    combined = sum(identity and intent for identity, intent in requests)
    assert identity_only == 2 and combined == 1
    return {'bad_query':bad,'bound_shops':[x[0] for x in bound],'scoped_shops':[x[0] for x in scoped], 'raw_tags':raw.tags,'escaped_tags':escaped.tags,'literal_text':''.join(escaped.data),'identity_only_effects':identity_only,'combined_policy_effects':combined}

LABS={'L45-02':lab}
if __name__=='__main__':
    for key in (sys.argv[1:] or LABS): print(key, LABS[key]())
