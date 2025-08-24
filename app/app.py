"""
app.py - Flask application using models for Contact Address Book
"""

from flask import Flask, render_template, request, redirect, url_for, flash
import time
from models import Contact

app = Flask(__name__)
app.secret_key = 'your-secret-key-change-this-in-production'

# Initialize contact model
contact_model = Contact()

def init_app():
    """Initialize the application and database"""
    # Wait for PostgreSQL to be ready
    time.sleep(5)
    # Create database table
    contact_model.create_table()
    print("Database initialized successfully!")

@app.route('/')
def index():
    """Display all contacts"""
    contacts = contact_model.get_all()
    return render_template('index.html', contacts=contacts)

@app.route('/add', methods=['GET', 'POST'])
def add_contact():
    """Add a new contact"""
    if request.method == 'POST':
        # Get form data
        contact_data = {
            'first_name': request.form.get('first_name', '').strip(),
            'last_name': request.form.get('last_name', '').strip(),
            'email': request.form.get('email', '').strip() or None,
            'phone': request.form.get('phone', '').strip() or None,
            'address': request.form.get('address', '').strip() or None,
            'city': request.form.get('city', '').strip() or None,
            'state': request.form.get('state', '').strip() or None,
            'zip_code': request.form.get('zip_code', '').strip() or None,
        }
        
        # Validate data
        is_valid, error_message = contact_model.validate_contact_data(contact_data)
        if not is_valid:
            flash(error_message, 'error')
            return render_template('add_contact.html', form_data=contact_data)
        
        # Create contact
        success, message = contact_model.create(contact_data)
        if success:
            flash(message, 'success')
            return redirect(url_for('index'))
        else:
            flash(message, 'error')
            return render_template('add_contact.html', form_data=contact_data)
    
    return render_template('add_contact.html')

@app.route('/edit/<int:contact_id>', methods=['GET', 'POST'])
def edit_contact(contact_id):
    """Edit an existing contact"""
    if request.method == 'POST':
        # Get form data
        contact_data = {
            'first_name': request.form.get('first_name', '').strip(),
            'last_name': request.form.get('last_name', '').strip(),
            'email': request.form.get('email', '').strip() or None,
            'phone': request.form.get('phone', '').strip() or None,
            'address': request.form.get('address', '').strip() or None,
            'city': request.form.get('city', '').strip() or None,
            'state': request.form.get('state', '').strip() or None,
            'zip_code': request.form.get('zip_code', '').strip() or None,
        }
        
        # Validate data
        is_valid, error_message = contact_model.validate_contact_data(contact_data)
        if not is_valid:
            flash(error_message, 'error')
            contact = contact_model.get_by_id(contact_id)
            return render_template('edit_contact.html', contact=contact, form_data=contact_data)
        
        # Update contact
        success, message = contact_model.update(contact_id, contact_data)
        if success:
            flash(message, 'success')
            return redirect(url_for('index'))
        else:
            flash(message, 'error')
            contact = contact_model.get_by_id(contact_id)
            return render_template('edit_contact.html', contact=contact, form_data=contact_data)
    
    # GET request - display edit form
    contact = contact_model.get_by_id(contact_id)
    if not contact:
        flash('Contact not found!', 'error')
        return redirect(url_for('index'))
    
    return render_template('edit_contact.html', contact=contact)

@app.route('/delete/<int:contact_id>')
def delete_contact(contact_id):
    """Delete a contact"""
    success, message = contact_model.delete(contact_id)
    if success:
        flash(message, 'success')
    else:
        flash(message, 'error')
    
    return redirect(url_for('index'))

@app.route('/search', methods=['GET', 'POST'])
def search():
    """Search contacts"""
    contacts = []
    search_term = ''
    
    if request.method == 'POST':
        search_term = request.form.get('search_term', '').strip()
        if search_term:
            contacts = contact_model.search(search_term)
    
    return render_template('search.html', contacts=contacts, search_term=search_term)

@app.route('/stats')
def stats():
    """Display contact statistics (bonus feature)"""
    total_contacts = contact_model.get_contact_count()
    return render_template('stats.html', total_contacts=total_contacts)

@app.route('/api/contacts')
def api_contacts():
    """API endpoint to get all contacts as JSON (bonus feature)"""
    contacts = contact_model.get_all()
    contacts_list = []
    
    for contact in contacts:
        contacts_list.append({
            'id': contact[0],
            'first_name': contact[1],
            'last_name': contact[2],
            'email': contact[3],
            'phone': contact[4],
            'address': contact[5],
            'city': contact[6],
            'state': contact[7],
            'zip_code': contact[8],
            'created_at': contact[9].isoformat() if contact[9] else None,
            'updated_at': contact[10].isoformat() if contact[10] else None,
        })
    
    return {'contacts': contacts_list, 'total': len(contacts_list)}

@app.route('/city/<city_name>')
def contacts_by_city(city_name):
    """Display contacts from a specific city"""
    contacts = contact_model.get_contacts_by_city(city_name)
    return render_template('city_contacts.html', contacts=contacts, city=city_name)

@app.route('/state/<state_name>')
def contacts_by_state(state_name):
    """Display contacts from a specific state"""
    contacts = contact_model.get_contacts_by_state(state_name)
    return render_template('state_contacts.html', contacts=contacts, state=state_name)

@app.errorhandler(404)
def page_not_found(e):
    """Handle 404 errors"""
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_server_error(e):
    """Handle 500 errors"""
    return render_template('500.html'), 500

if __name__ == '__main__':
    # Initialize database on startup
    init_app()
    
    # Run the Flask application
    app.run(host='0.0.0.0', port=5000, debug=True)