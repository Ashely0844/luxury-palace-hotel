import os

# This tells Flask to use Render's database if it exists, otherwise use local
app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL', 'mysql://root:@localhost/palace_db')

app = Flask(__name__)
app.config['SEND_FILE_MAX_AGE_DEFAULT'] = 0
app.secret_key = 'palace_luxury_secure_key_123'

# --- DATABASE CONFIGURATION ---
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:@localhost/palace_db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# --- MODELS ---
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    fullname = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    password = db.Column(db.String(100), nullable=False)
    role = db.Column(db.String(10), default='guest')

class Room(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    room_no = db.Column(db.String(10), unique=True, nullable=False)
    room_type = db.Column(db.String(50), nullable=False)
    status = db.Column(db.String(20), default="Available")

class Booking(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    guest_name = db.Column(db.String(100))
    room_number = db.Column(db.String(10))
    date = db.Column(db.String(50))
    phone = db.Column(db.String(20))
    payment_method = db.Column(db.String(20))

class Message(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    guest_name = db.Column(db.String(100))
    email = db.Column(db.String(100))
    content = db.Column(db.Text)
    status = db.Column(db.String(20), default="Unread")

# --- PUBLIC ROUTES ---

@app.route('/')
def index():
    showcase_rooms = Room.query.filter_by(status="Available").limit(3).all()
    return render_template('index.html', rooms=showcase_rooms)

@app.route('/welcome')
def welcome():
    return render_template('welcome.html')

@app.route('/amenities')
def amenities():
    return render_template('amenities.html')

@app.route('/rooms')
def rooms():
    all_rooms = Room.query.filter_by(status="Available").all()
    return render_template('rooms.html', rooms=all_rooms)

@app.route('/success')
def success():
    return render_template('success.html')

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        name = request.form.get('fullname')
        email = request.form.get('email', '').strip().lower()
        pwd = request.form.get('password', '').strip()
        user_role = 'staff' if email.endswith("@palace.com") else 'guest'
        if User.query.filter_by(email=email).first():
            flash("Email already registered!")
            return redirect(url_for('signup'))
        db.session.add(User(fullname=name, email=email, password=pwd, role=user_role))
        db.session.commit()
        flash("Account created! Please log in.")
        return redirect(url_for('login'))
    return render_template('signup.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        e = request.form.get('email', '').strip().lower()
        p = request.form.get('password', '').strip()
        user = User.query.filter_by(email=e).first()
        if user and user.password == p:
            session.clear()
            session['user_id'] = user.id
            session['role'] = user.role.strip().lower()
            session['name'] = user.fullname
            return redirect(url_for('dashboard' if session['role'] == 'staff' else 'rooms'))
        flash("Invalid email or password.")
    return render_template('login.html')

@app.route('/booking', methods=['GET', 'POST'])
def booking():
    if request.method == 'POST':
        new_b = Booking(
            guest_name=request.form.get('guest_name'),
            room_number=request.form.get('room_number'),
            date=request.form.get('booking_date'),
            phone=request.form.get('phone_number'),
            payment_method=request.form.get('payment_method')
        )
        room = Room.query.filter_by(room_no=new_b.room_number).first()
        if room:
            room.status = "Occupied"
        db.session.add(new_b)
        db.session.commit()
        session.pop('_flashes', None)
        return redirect(url_for('success'))
    return render_template('booking.html', rooms=Room.query.filter_by(status="Available").all())

# --- STAFF DASHBOARD ROUTES ---

@app.route('/dashboard')
def dashboard():
    if session.get('role') != 'staff':
        return redirect(url_for('login'))
    return render_template('dashboard.html',
                           rooms=Room.query.all(),
                           bookings=Booking.query.all(),
                           messages=Message.query.all(),
                           name=session.get('name'))

@app.route('/add_room', methods=['POST'])
def add_room():
    """Restored: Handles adding new rooms from the dashboard"""
    if session.get('role') != 'staff': return redirect(url_for('login'))
    r_no = request.form.get('room_no')
    r_type = request.form.get('room_type')
    if not Room.query.filter_by(room_no=r_no).first():
        db.session.add(Room(room_no=r_no, room_type=r_type))
        db.session.commit()
        flash(f"Room {r_no} added!")
    return redirect(url_for('dashboard'))

@app.route('/checkout/<int:room_id>', methods=['POST'])
def checkout(room_id):
    if session.get('role') != 'staff': return redirect(url_for('login'))
    room = Room.query.get(room_id)
    if room:
        room.status = "Available"
        db.session.commit()
    return redirect(url_for('dashboard'))

@app.route('/delete_room/<int:room_id>', methods=['POST'])
def delete_room(room_id):
    """Restored: Handles deleting rooms from the dashboard"""
    if session.get('role') != 'staff': return redirect(url_for('login'))
    room = Room.query.get(room_id)
    if room:
        db.session.delete(room)
        db.session.commit()
    return redirect(url_for('dashboard'))

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

# --- DB SETUP ---
def setup_database():
    with app.app_context():
        db.create_all()
        if not User.query.filter_by(email="admin@palace.com").first():
            db.session.add(User(fullname="Admin", email="admin@palace.com", password="admin123", role="staff"))
            db.session.commit()

if __name__ == '__main__':
    setup_database()
    app.run(debug=True)
