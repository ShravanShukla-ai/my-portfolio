import requests
from nicegui import ui

# --- PAGE STYLING AND DYNAMIC BACKGROUND ---
ui.add_head_html('''
<style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700&display=swap');
    body {
        font-family: 'Poppins', sans-serif;
        background-color: #ffffff; /* White background */
        color: #1f2937; /* Dark gray text for readability */
        scroll-behavior: smooth;
    }
    .card-hover {
        transition: transform 0.3s ease-in-out, box-shadow 0.3s ease-in-out;
    }
    .card-hover:hover {
        transform: translateY(-10px);
        box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.1), 0 10px 10px -5px rgba(0, 0, 0, 0.04);
    }
    /* Animation for sections to fade in on scroll */
    .reveal {
        opacity: 0;
        transform: translateY(50px);
        transition: opacity 0.8s ease-out, transform 0.8s ease-out;
    }
    .reveal.visible {
        opacity: 1;
        transform: translateY(0);
    }
    #vanta-bg {
        position: fixed;
        width: 100%;
        height: 100%;
        z-index: -1;
        top: 0;
        left: 0;
    }
</style>
''')

# --- JAVASCRIPT FOR DYNAMIC BACKGROUND AND SCROLL ANIMATIONS ---
ui.add_body_html('''
    <div id="vanta-bg"></div>
    <script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r134/three.min.js"></script>
    <script src="https://cdn.jsdelivr.net/npm/vanta@latest/dist/vanta.fog.min.js"></script>
    <script>
    VANTA.FOG({
      el: "#vanta-bg",
      mouseControls: true,
      touchControls: true,
      gyroControls: false,
      minHeight: 200.00,
      minWidth: 200.00,
      highlightColor: 0x63b3ed,
      midtoneColor: 0x4299e1,
      lowlightColor: 0x2b6cb0,
      baseColor: 0xffffff,
      blurFactor: 0.60,
      speed: 1.50,
      zoom: 0.80
    })
    </script>
    <script>
      const observer = new IntersectionObserver((entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            entry.target.classList.add('visible');
          }
        });
      });

      // We will add the 'reveal' class to elements in Python
      // and this script will find them and observe them.
      document.addEventListener('DOMContentLoaded', () => {
        const revealElements = document.querySelectorAll('.reveal');
        revealElements.forEach((el) => observer.observe(el));
      });
    </script>
''')

# --- PAGE SETUP ---
ui.page_title('Shravan Shukla | Python Developer')

# --- AI CHATBOT FUNCTIONALITY ---
def get_ai_response(user_message):
    """A rule-based AI to answer questions based on resume info."""
    user_message = user_message.lower()
    
    if "skill" in user_message or "proficient" in user_message or "language" in user_message:
        return "Shravan is an advanced Python developer with strong skills in SQL, HTML, CSS, and JavaScript. He is proficient with frameworks like Django and Flask, and databases such as MySQL, SQLite, and PostgreSQL."
    elif "project" in user_message:
        return "He has worked on several key projects, including a Library Management System API, an E-commerce Product Catalog API, and a Hostel Management System. You can see more details in the 'Key Projects' section of his portfolio."
    elif "experience" in user_message or "work" in user_message:
        return "Shravan has practical experience as a Freelance Educator, teaching programming and mathematics, and as a Content Writing Intern at Transformer Solution Limited, where he developed strong technical communication skills."
    elif "contact" in user_message or "email" in user_message:
        return "You can contact Shravan by filling out the 'Get In Touch' form at the bottom of his portfolio. He's always open to discussing new opportunities!"
    elif "hello" in user_message or "hi" in user_message:
        return "Hello! I'm Shravan's AI assistant. How can I help you learn more about his skills and projects today?"
    else:
        return "That's a great question! For specific details, I recommend reaching out to Shravan directly via the contact form. He'd be happy to connect with you."

def open_ai_chat():
    with ui.dialog() as dialog, ui.card().classes('w-full max-w-lg'):
        with ui.card_section().classes('bg-blue-600 text-white'):
            ui.label('Chat with my AI Assistant').classes('text-xl font-bold')
        
        chat_messages = ui.column().classes('w-full p-4 gap-4 h-64 overflow-y-auto')
        
        async def send_message_from_input():
            user_message = text_input.value
            if not user_message: return
            with chat_messages:
                ui.chat_message(user_message, sent=True, name='You')
            text_input.value = ''
            ai_response = get_ai_response(user_message)
            with chat_messages:
                ui.chat_message(ai_response, sent=False, name='AI Assistant', avatar='https://robohash.org/ShravanAI')

        with ui.card_section().classes('flex items-center'):
            text_input = ui.input(placeholder='Ask about my skills...').classes('flex-grow').on('keydown.enter', send_message_from_input)
            ui.button(icon='send', on_click=send_message_from_input).props('round flat')
    dialog.open()

# --- HEADER ---
with ui.header(elevated=True).classes('p-4 bg-white/80 backdrop-blur-sm text-gray-800 shadow-md'):
    with ui.row().classes('w-full items-center justify-between max-w-7xl mx-auto'):
        ui.label('Shravan Shukla').classes('text-3xl font-bold text-blue-600')
        with ui.row().classes('gap-6 items-center'):
            ui.link('GitHub', 'https://github.com/shravanShukla-ai', new_tab=True).classes('text-lg hover:text-blue-600 transition-colors')
            ui.link('LinkedIn', 'https://linkedin.com/in/ShuklaShravan/', new_tab=True).classes('text-lg hover:text-blue-600 transition-colors')
            ui.link('Contact Me', '#contact').classes('bg-blue-600 text-white px-4 py-2 rounded-lg font-semibold hover:bg-blue-700 transition-colors')

# --- MAIN CONTENT ---
with ui.column().classes('mx-auto p-4 md:p-8 gap-16 md:gap-24 max-w-7xl'):

    # --- HERO SECTION ---
    with ui.row().classes('w-full items-center min-h-[80vh] gap-8 flex-wrap'):
        # Text content on the left
        with ui.column().classes('gap-2 text-gray-800 flex-1'):
            ui.label('Python Backend Developer').classes('text-2xl opacity-80 reveal')
            ui.label('Building Robust & Scalable Web Solutions.').classes('text-5xl md:text-6xl font-bold reveal').style('animation-delay: 0.2s;')
            ui.markdown(
                "Highly motivated developer proficient in Django, Flask, and RESTful API design. "
                "Eager to contribute to innovative projects in a collaborative, growth-focused environment."
            ).classes('text-xl opacity-90 max-w-3xl reveal').style('animation-delay: 0.4s;')
            with ui.row().classes('mt-6 gap-4 reveal').style('animation-delay: 0.6s;'):
                ui.button('My Projects', on_click=lambda: ui.run_javascript('document.getElementById("projects").scrollIntoView({ behavior: "smooth" })')).props('icon=arrow_downward size=lg')
                ui.button('Chat with my AI Assistant', on_click=open_ai_chat).props('icon=smart_toy size=lg color=blue-600 outline')
        
        # Your photo on the right
        with ui.column().classes('items-center justify-center flex-1 reveal').style('animation-delay: 0.8s;'):
            ui.image("https://i.postimg.cc/cC50Cdc2/generation-9a6a35c5-e984-4f16-b68d-78d16213a06f.png").classes('w-64 h-64 md:w-80 md:h-80 rounded-full object-cover shadow-2xl ring-4 ring-blue-500/50')

    # --- SKILLS SECTION ---
    with ui.column().classes('w-full items-center reveal'):
        ui.label('Core Competencies').classes('text-4xl font-bold text-center')
    skills = {
        "Languages": ("code", "Python (Advanced), SQL, HTML, CSS, JavaScript, C, C++"),
        "Frameworks": ("developer_board", "Django, Flask, Django REST Framework"),
        "Databases": ("storage", "MySQL, SQLite, PostgreSQL"),
        "Tools & Platforms": ("build", "Git, GitHub, VS Code, Postman, Docker, AWS")
    }
    with ui.grid().classes('grid-cols-1 md:grid-cols-2 gap-8 w-full reveal'):
        for category, (icon, skill_list) in skills.items():
            with ui.card().classes('w-full card-hover bg-white text-gray-800'):
                with ui.card_section():
                    with ui.row().classes('items-center gap-4'):
                        ui.icon(icon, size='lg', color='blue-600')
                        ui.label(category).classes('text-xl font-semibold text-blue-600')
                    ui.separator().classes('my-4 bg-gray-200')
                    ui.label(skill_list)
    
    # --- WORK EXPERIENCE SECTION ---
    with ui.column().classes('w-full items-center reveal'):
        ui.label('Work Experience').classes('text-4xl font-bold text-center')
    with ui.column().classes('w-full gap-8 reveal'):
        with ui.card().classes('w-full card-hover bg-white text-gray-800'):
            with ui.card_section():
                ui.label('Freelance Educator').classes('text-xl font-semibold')
                ui.label('Self-Employed, Surat, Gujarat | Jan 2022 - Present').classes('text-gray-500')
                ui.markdown("""
                - Taught programming and mathematics to high school students for 2+ years, enhancing problem-solving skills.
                - Provided personalized home tuition for 3+ years, adapting teaching methods to individual learning styles.
                """).classes('mt-2')
        with ui.card().classes('w-full card-hover bg-white text-gray-800'):
            with ui.card_section():
                ui.label('Content Writing Intern').classes('text-xl font-semibold')
                ui.label('Transformer Solution Limited, Surat, Gujarat | Jan 2023 - Apr 2023').classes('text-gray-500')
                ui.markdown("""
                - Created and edited technical and non-technical content for company platforms for 4 months.
                - Developed strong attention to detail and ability to articulate complex information clearly.
                """).classes('mt-2')

    # --- PROJECTS SECTION ---
    with ui.column().classes('w-full items-center reveal').props('id="projects"') as projects_section:
        ui.label('Key Projects').classes('text-4xl font-bold text-center')
    projects = [
        {'name': 'Library Management System RESTful API','description': 'Developed a complete backend solution using Django REST Framework with JWT authentication. Implemented CRUD operations, a borrowing system, and interactive API documentation with Swagger.','tech': 'Python, Django REST Framework, MySQL','link': '#'},
        {'name': 'E-commerce Product Catalog API','description': 'Built a RESTful API for product catalog management with categories and user reviews, enabling efficient data handling.','tech': 'Python, Django/Flask, MySQL','link': '#'},
        {'name': 'Hostel Management System','description': 'Engineered the database schema and backend functionalities for room allocation, student registration, and fee management.','tech': 'PHP, MySQL, HTML, CSS','link': '#'},
        {'name': 'TripHorizon Travel Management System','description': 'Designed a comprehensive travel management system with user authentication and booking management.','tech': 'PHP, MySQL, HTML, CSS','link': '#'}
    ]
    with ui.grid().classes('grid-cols-1 md:grid-cols-2 gap-8 reveal'):
        for project in projects:
            with ui.card().classes('w-full card-hover bg-white text-gray-800'):
                with ui.card_section():
                    ui.label(project['name']).classes('text-xl font-semibold')
                    ui.label(project['description']).classes('text-gray-600 mt-1')
                ui.separator().classes('bg-gray-200')
                with ui.card_section():
                    ui.label('Tech Stack:').classes('font-semibold text-blue-600')
                    ui.label(project['tech'])
                if project['link'] != '#':
                    with ui.card_actions().classes('justify-end'):
                        ui.button('View Project', on_click=lambda p=project: ui.open(p['link'], new_tab=True)).props('icon=open_in_new flat text-color=blue-600')

    # --- CONTACT FORM SECTION ---
    with ui.column().classes('w-full items-center gap-4 p-8 bg-white rounded-lg shadow-2xl reveal').props('id="contact"') as contact_section:
        ui.icon('mail', size='xl', color='blue-600')
        ui.label('Get In Touch').classes('text-4xl font-bold')
        ui.markdown("Have a question or a project in mind? Send me a message!").classes('text-lg text-gray-600 text-center max-w-xl')
        
        formspree_id = "xldwrngo"
        formspree_url = f"https://formspree.io/f/{formspree_id}"

        name_input = ui.input(label='Your Name').props('outlined').classes('w-full max-w-md')
        email_input = ui.input(label='Your Email').props('outlined').classes('w-full max-w-md')
        message_input = ui.textarea(label='Your Message').props('outlined').classes('w-full max-w-md')

        def send_form():
            data = {'name': name_input.value, 'email': email_input.value, 'message': message_input.value}
            try:
                # Adding a timeout to the request for better error handling
                response = requests.post(formspree_url, data=data, timeout=5)
                if response.ok:
                    ui.notify('Message sent successfully! Thank you.', color='positive')
                    name_input.value = ''; email_input.value = ''; message_input.value = ''
                else:
                    # Providing a more specific error message if possible
                    ui.notify(f'Failed to send message. Status: {response.status_code}. Please try again.', color='negative')
            except requests.exceptions.RequestException as e:
                # Catching network-specific errors
                ui.notify(f'A network error occurred. Please check your connection and try again.', color='negative')

        ui.button('Send Message', on_click=send_form).props('size=lg').classes('mt-4 bg-blue-600 hover:bg-blue-700')

# --- FOOTER ---
with ui.footer().classes('p-6 bg-white text-gray-800 text-center border-t'):
    ui.label('© 2025 Shravan Shukla. Designed with Python & NiceGUI.')

# --- RUN THE APP ---
ui.run(host='0.0.0.0')