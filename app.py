from flask import Flask, render_template, request, jsonify, redirect, url_for
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

app = Flask(__name__)

# ── CONFIG ────────────────────────────────────────────────────────────────────
CONTACT_EMAIL = "info@asquaresol.com"
PHONE         = "+919321556059"
PHONE_DISPLAY = "+91 9321556059"
WHATSAPP_NUM  = "919321556059"

# ── DATA ─────────────────────────────────────────────────────────────────────

PRODUCTS = {
    'cables-wires': {
        'title': 'Cables,Wires & Accesories', 'icon': '🔌', 
        'imgs': ['cables-wires.jpg', 'cables-wires-2.jpg', 'cables-wires-3.jpg','cables-wires-4.jpg','cables-wires-5.jpg','cables-wires-6.jpg'],
        'img': 'cables-wires.jpg',
        'sub': 'Full range of LT, HT, ELV and EHV cables',
        'desc': 'A Square Solutions offers a comprehensive range of cables and wires to meet the demands of residential, commercial and industrial applications. We supply from leading manufacturers including KEI, Ravin Cables, Prysmian and 3M.',
        'items': ['Building House Wires', 'Single and Multicore Flexible Cables', 'LT Power & Control Cables', 'HT Power Cables', 'EHV Cables', 'Instrumentation Cables', 'Communication, DATA & Solar Cables', 'Fire Survival Cables', 'Welding Cables', 'HT & LT Cable Jointing Kits', 'Heat Shrink & Cold Shrink Termination Kits', 'Waterproof & Insulating Tapes', 'Lugs & Glands']
    },
    'light-fittings': {
        'title': 'Light Fittings & Luminaires', 'icon': '💡',
        'imgs': ['light-fittings.jpg', 'lighting-control.jpg', 'lamps.jpg', 'solar-led.jpg','light-fittings1.jpg'],
        'img': 'light-fittings.jpg',
        'sub': 'Domestic, commercial, industrial lighting, controls and solar LED',
        'desc': 'Our comprehensive luminaire and lighting range covers every application from domestic interiors to large-scale industrial environments. Includes advanced lighting control systems, lamps, bulbs, tubes and complete solar LED solutions. We carry Philips, Upshine, Passun, Lendian and other premium brands.',
        'items': ['Domestic & Commercial Luminaires', 'Industrial Luminaires', 'Flood Light & Street Light Luminaires', 'Decorative LED Light Fittings & Pendants', 'All Types of Lamps, Drivers & Power Supplies', 'Emergency Kits', 'High Bay Lights', 'Panel Lights', 'Downlights & Spotlights', 'Dimmer Switches & Presence Detectors', 'DALI Lighting Control Systems', 'Wireless & Smart Lighting Control', 'LED GLS, Candle & Fancy Lamps', 'LED Tubes, Battens & Panels', 'CFL, Halogen & HID Lamps', 'Solar PV Panels (Mono & Poly)', 'Solar Street Lights (Integrated & Split)', 'Solar Garden & Pathway Lights', 'Solar Flood Lights', 'Solar Charge Controllers & Inverters']
    },
    'wiring-accessories': {
        'title': 'Wiring Accessories', 'icon': '🔧', 
        'imgs': ['wiring-accessories.jpg', 'wiring-accessories-2.jpg','wiring-accessories-5.jpg','wiring-accessories-6.jpg','wiring-accessories-7.jpg'],
        'img': 'wiring-accessories.jpg',
        'sub': 'Modular, industrial and flame-proof accessories',
        'desc': 'Complete range of wiring accessories for every installation type, from residential modular switches to industrial and flame-proof fittings.',
        'items': ['Modular Wiring Accessories', 'Industrial Wiring Accessories', 'Flame and Explosion Proof Accessories', 'Adaptor Boxes', 'Floor Boxes', 'Junction Boxes', 'PVC & GI Conduits and Accessories', 'Low Voltage Apparatus & Connectors', 'Manual & Automatic Transfer Switches', 'Change Over Switches']
    },
    'cable-management': {
        'title': 'Cable Management & Accesories', 'icon': '🏗️',
        'imgs': ['cable-trays.jpg', 'steel-trunking.jpg', 'pvc-trunking.jpg','cable-1.jpg','cable-2.jpg','cable-3.jpg','cable-4.jpg'],
        'img': 'cable-trays.jpg',
        'sub': 'Cable trays, conduits, steel & PVC trunking systems',
        'desc': 'Comprehensive cable management solutions including cable ladder, tray, steel trunking and PVC trunking systems for all types of building and infrastructure projects.',
        'items': ['Cable Ladder Systems', 'Cable Trays', 'GI & PVC Conduits', 'Conduit Accessories', 'Supports, Structures & Clamps', 'Pre-galvanised Steel Trunking', 'Powder-coated Steel Trunking', 'Dado & Skirting Trunking', 'Compartment Trunking', 'Maxi Trunking', 'PVC Mini & Maxi Trunking', 'Flexible & Rigid PVC Conduit', 'Inspection Bends & Elbows', 'Clips, Saddles & Fixings', 'Couplers, Bends & Tees', 'Hardware & Fasteners']
    },
    'switchgear': {
        'title': 'Switchgear Distribution', 'icon': '⚙️', 
        'imgs': ['switchgear.jpg', 'switchgear-2.jpg', 'switchgear-3.jpg', 'switchgear-4.jpg', 'switchgear-5.jpg', 'switchgear-6.jpg', 'switchgear-7.jpg', 'switchgear-8.jpg'],
        'img': 'switchgear.jpg',
        'sub': 'HT/LT switchgear, ACB, MCCB, MCB and VCB panels',
        'desc': 'Full range of switchgear and distribution equipment from leading global manufacturers for all voltage levels and applications.',
        'items': ['Air Circuit Breakers (ACB)', 'Moulded Case Circuit Breakers (MCCB)', 'Miniature Circuit Breakers (MCB)', 'Residual Current Devices (RCCB/RCBO)', 'Vacuum Circuit Breakers (VCB)', 'Distribution Boards & Panels', 'Busbar Trunking Systems', 'HT Ring Main Units (RMU)', 'Power & Distribution Transformers', 'Metering Panels & Energy Meters']
    },
    'circuit-protection': {
        'title': 'Circuit Protection', 'icon': '🛡️', 
        'imgs': ['circuit-protection.jpg', 'circuit-protection-2.jpg', 'circuit-protection-3.jpg', 'circuit-protection-4.jpg', 'circuit-protection-5.jpg', 'circuit-protection-6.jpg', 'circuit-protection-7.jpg'],
        'img': 'circuit-protection.jpg',
        'sub': 'MCBs, RCCBs, fuses and surge protection',
        'desc': 'Comprehensive circuit protection solutions for all types of electrical installations, from domestic consumer units to industrial distribution systems.',
        'items': ['Miniature Circuit Breakers (MCB)', 'Residual Current Circuit Breakers (RCCB)', 'RCBO Combined Units', 'Consumer Units & Boards', 'Fuse Gear & Switch Fuses', 'HRC Fuses & Fuse Bases', 'Surge Protection Devices (SPD)', 'Overvoltage Protection', 'Phase Failure Relays', 'Earth Leakage Relays']
    },
    'plumbing-accessories': {
        'title': 'Plumbing Accessories', 'icon': '🚰',
        'imgs': ['plumbing-accessories.jpg', 'plumbing-accessories-2.jpg', 'plumbing-accessories-3.jpg'],
        'img': 'plumbing-accessories.jpg',
        'sub': 'Pipes, fittings, valves and plumbing hardware for MEP projects',
        'desc': 'A Square Solutions supplies a full range of plumbing pipes, fittings, valves and hardware for residential, commercial and industrial projects, sourced from trusted manufacturers to ensure durability and code compliance.',
        'items': ['CPVC & PVC Pipes', 'GI & MS Pipes', 'Pipe Fittings & Couplers', 'Ball Valves & Gate Valves', 'Check & Non-Return Valves', 'Butterfly Valves', 'Solenoid Valves', 'Water Meters', 'Pressure Reducing Valves', 'Strainers & Filters', 'Flexible Hoses & Connectors', 'Water Tanks & Accessories', 'Sanitary Fittings', 'Pipe Clamps & Supports', 'Plumbing Sealants & Tapes']
    },
    'power-protection': {
        'title': 'Power Protection', 'icon': '🔋', 
        'imgs': ['power-protection.jpg', 'power-protection-2.jpg', 'power-protection-3.jpg', 'power-protection-4.jpg', 'power-protection-5.jpg', 'power-protection-6.jpg', 'power-protection-7.jpg', 'power-protection-8.jpg'],
        'img': 'power-protection.jpg',
        'sub': 'UPS, AVR, inverters and battery solutions',
        'desc': 'Reliable power protection solutions ensuring continuity of critical operations, from small UPS units to large-scale data centre power protection systems.',
        'items': ['Uninterruptible Power Supplies (UPS)', 'Automatic Voltage Regulators (AVR)', '1-Phase & 3-Phase Inverters', 'Lead Acid Batteries', 'Lithium-Ion Batteries', 'Super Capacitor Battery Banks', 'Online UPS Systems', 'Offline UPS Systems', 'Generator Transfer Switches']
    },
    'lightning-protection': {
        'title': 'Lightning Protection & Earthing Accessories', 'icon': '⚡', 
        'imgs': ['lightning-protection.jpg', 'lightning-protection-2.jpg', 'lightning-protection-3.jpg', 'lightning-protection-4.jpg', 'lightning-protection-5.jpg', 'lightning-protection-6.jpg', 'lightning-protection-7.jpg'],
        'img': 'lightning-protection.jpg',
        'sub': 'Complete earthing and lightning protection systems',
        'desc': 'Comprehensive lightning protection and earthing solutions to safeguard structures, equipment and personnel from lightning strikes and electrical surges.',
        'items': ['Lightning Protection Systems', 'Early Streamer Emission (ESE) Air Terminals', 'Earthing Material & Accessories', 'Surge Protection Devices', 'Earthing Compound', 'Aluminium & Copper Tapes', 'Earth Rods & Clamps', 'Bonding Equipment', 'Lightning Risk Assessment']
    },
    'security-fire': {
        'title': 'Security & Fire Alarms', 'icon': '🔒', 
        'imgs': ['security-fire.jpg', 'security-fire-2.jpg', 'security-fire-3.jpg', 'security-fire-4.jpg', 'security-fire-5.jpg', 'security-fire-6.jpg', 'security-fire-7.jpg', 'security-fire-8.jpg'],
        'img': 'security-fire.jpg',
        'sub': 'CCTV, access control, fire detection and PA systems',
        'desc': 'Integrated security and fire safety solutions for commercial, industrial and residential properties, ensuring the protection of people and assets.',
        'items': ['CCTV Systems & Cameras', 'Access Control Systems', 'Intrusion Detection Systems', 'Fire Alarm Systems', 'Public Address (PA) Systems', 'EAS Anti-Theft Systems', 'Video Door Entry Systems', 'Perimeter Security Systems', 'Smoke & Heat Detectors']
    },
    'ventilation': {
        'title': 'Mechanical Equipment & Accessories', 'icon': '🌀', 
        'imgs': ['ventilation.jpg', 'ventilation-2.jpg', 'ventilation-3.jpg'],
        'img': 'ventilation.jpg',
        'sub': 'HVAC, fans, ducting and air movement solutions',
        'desc': 'Complete ventilation and air movement solutions for residential, commercial and industrial applications, ensuring comfortable and healthy indoor environments.',
        'items': ['HVAC Systems', 'Split Air Conditioning Units', 'Chillers & Precision Units', 'Ducting Systems', 'Grills & Dampers', 'Fire Dampers', 'Axial Fans', 'Centrifugal Fans', 'Exhaust Fans', 'Kitchen Extract Systems', 'Air Handling Units (AHU)']
    },
    'generators': {
        'title': 'Generators', 'icon': '🔌', 
        'imgs': ['generators.jpg', 'generators-2.jpg', 'generators-3.jpg', 'generators-4.jpg', 'generators-5.jpg', 'generators-6.jpg'],
        'img': 'generators.jpg',
        'sub': 'Diesel and gas generators for standby and prime power',
        'desc': 'Reliable power generation solutions for standby, prime and continuous power applications across a wide range of kVA ratings.',
        'items': ['Diesel Generators', 'Gas Generators', 'Silent Canopy Generators', 'Open Frame Generators', 'Automatic Transfer Switches (ATS)', 'Generator Control Panels', 'Synchronisation Panels', 'Load Banks', 'Generator Maintenance Services']
    },
    'bespoke': {
        'title': 'Bespoke Requirements', 'icon': '📋', 
        'imgs': ['bespoke.jpg', 'bespoke-2.jpg', 'bespoke-3.jpg'],
        'img': 'bespoke.jpg',
        'sub': 'Custom procurement solutions for unique project needs',
        'desc': 'Every major project has unique requirements. Our team specialises in sourcing hard-to-find products, fulfilling large-volume orders and managing complex international procurement with full documentation support.',
        'items': ['Specialised Product Sourcing', 'Large Volume Procurement', 'International Shipping & Documentation', 'Project-Specific Packaging', 'Factory Inspection Coordination', 'Testing & Certification Support', 'Consolidated Shipments', 'Just-In-Time Delivery', 'Value Engineering Advice']
    },
}

BRANDS = {
    'schneider':     {'name': 'Schneider Electric',   'img': 'schneider.png',   'color': '#3DCD58', 'desc': 'Schneider Electric is a global specialist in energy management and automation, offering integrated solutions across energy and infrastructure, industrial processes, building automation and data centres.', 'products': 'ACBs, MCCBs, MCBs, switchgear, busbar trunking, transformers, UPS, energy meters and building management systems.'},
    'siemens':       {'name': 'Siemens',               'img': 'siemens.png',     'color': '#009999', 'desc': 'Siemens is a global powerhouse in electronics and electrical engineering, operating in industry, energy and healthcare sectors with a strong presence in automation and digitalization.', 'products': 'Circuit breakers, switchgear, motors, drives, PLCs, building technologies and smart infrastructure solutions.'},
    'abb':           {'name': 'ABB',                   'img': 'abb.png',         'color': '#CC0000', 'desc': 'ABB is a leading global technology company that energizes the transformation of society and industry to achieve a more productive, sustainable future.', 'products': 'Drives, motors, robotics, circuit breakers, switchgear, transformers and industrial automation solutions.'},
    'cs-electric':   {'name': 'C&S Electric',          'img': 'cs-electric.png', 'color': '#003399', 'desc': 'C&S Electric is a leading Indian manufacturer of electrical switchgear and protection equipment, known for quality and reliability across HT and LT product ranges.', 'products': 'MCBs, MCCBs, ACBs, fuse gear, distribution boards, bus ducts and metering solutions.'},
    'kei':           {'name': 'KEI Wires & Cables',    'img': 'kei.png',         'color': '#003366', 'desc': 'KEI Industries is one of India\'s leading manufacturers of cables and wires, serving industries ranging from power to defence with high-quality products.', 'products': 'LT and HT power cables, instrumentation cables, stainless steel wires, winding wires and house wires.'},
    'eaton':         {'name': 'Eaton',                 'img': 'eaton.png',       'color': '#D71A21', 'desc': 'Eaton is a global power management company providing energy-efficient solutions that help manage electrical, hydraulic and mechanical power more efficiently, reliably and safely.', 'products': 'LED lighting, circuit protection, UPS systems, power distribution and surge protection.'},
    'bajaj':         {'name': 'Bajaj Electricals',     'img': 'bajaj.png',       'color': '#D40000', 'desc': 'Bajaj Electricals is a diversified conglomerate with a strong presence in consumer products and professional luminaires, trusted across India for decades.', 'products': 'LED luminaires, fans, appliances, street lighting, high-mast lighting and industrial lighting solutions.'},
    'havells':       {'name': 'Havells',               'img': 'havells.png',     'color': '#CC0000', 'desc': 'Havells India is one of the largest and fastest-growing electrical and power distribution equipment manufacturers with a global footprint.', 'products': 'MCBs, distribution boards, cables, switches, fans, water heaters, LED lighting and domestic appliances.'},
    'raychem':       {'name': 'Raychem (TE Connectivity)', 'img': 'raychem.png', 'color': '#FF6600', 'desc': 'Raychem, from TE Connectivity, is the world leader in heat shrink technology for power cable jointing, terminations and insulation systems.', 'products': 'Heat shrink cable joints, cold shrink terminations, cable accessories, insulation solutions and connectors.'},
    'philips':       {'name': 'Philips Lighting',      'img': 'philips.png',     'color': '#0077CC', 'desc': 'Philips Lighting (now Signify) is the world leader in lighting for professionals and consumers, delivering LED solutions with exceptional energy savings.', 'products': 'LED lamps, luminaires, drivers, street lighting, office lighting, industrial lighting and smart lighting controls.'},
    'ravin':         {'name': 'Ravin Cables',          'img': 'ravin.png',       'color': '#009933', 'desc': 'Ravin Cables is a trusted Indian manufacturer of a wide range of cables for residential, commercial and industrial applications, known for consistent quality.', 'products': 'House wires, flexible cables, LT power cables, control cables and armoured cables.'},
    'anchor':        {'name': 'Anchor by Panasonic',   'img': 'anchor.png',      'color': '#0033AA', 'desc': 'Anchor by Panasonic is one of India\'s most trusted wiring accessories brands, offering a complete range of modular and industrial electrical products.', 'products': 'Modular switches, sockets, MCBs, distribution boards, wiring accessories and conduits.'},
    'bhartia-bch':   {'name': 'Bhartia BCH',           'img': 'bhartia-bch.png', 'color': '#333333', 'desc': 'Bhartia BCH is an established player in the electrical sector, providing quality electrical products and solutions for construction and industrial projects.', 'products': 'Wiring accessories, distribution boards, MCBs, earthing systems and industrial electrical components.'},
    'fcg':           {'name': 'FCG',                   'img': 'fcg.png',         'color': '#CC0000', 'desc': 'FCG is an ISO 9001 certified company specialising in high-quality electrical components and systems for commercial and industrial installations.', 'products': 'Electrical panels, distribution equipment, protection devices and industrial electrical components.'},
    'lauritz-knudsen': {'name': 'Lauritz Knudsen',     'img': 'lauritz-knudsen.png', 'color': '#003366', 'desc': 'Lauritz Knudsen (L&K) is a trusted name in electrical wiring accessories and switchgear, known for durable and reliable products for residential and commercial installations.', 'products': 'Modular switches, sockets, MCBs, distribution boards and wiring accessories.'},
    'remedies-earthing': {'name': 'Remedies Earthing Company', 'img': 'remedies-earthing.png', 'color': '#4a7c59', 'desc': 'Remedies Earthing Company is a specialist manufacturer of earthing and grounding products, providing reliable solutions for electrical safety and lightning protection.', 'products': 'Earthing electrodes, earth enhancement compounds, copper bonded rods, earthing accessories and grounding systems.'},
    'norisys':       {'name': 'Norisys Switches',      'img': 'norisys.png',     'color': '#c0392b', 'desc': 'Norisys is a premium Indian brand offering high-quality modular wiring accessories and switches, combining style with robust performance.', 'products': 'Modular switches, sockets, dimmers, fan regulators, data accessories and distribution boards.'},
    'ultra-cab':     {'name': 'Ultra Cab',             'img': 'ultra-cab.png',   'color': '#2c3e50', 'desc': 'Ultra Cab is a reputed manufacturer of electrical cables and wires, delivering consistent quality for domestic, commercial and industrial wiring applications.', 'products': 'Building wires, flexible cables, LT power cables, control cables and speciality cables.'},
    'emerson':       {'name': 'Emerson',               'img': 'emerson.png',     'color': '#1b4f8a', 'desc': 'Emerson is a global technology and engineering company providing innovative solutions for industrial, commercial and residential markets, with a strong focus on power quality.', 'products': 'UPS systems, precision cooling, power distribution, voltage regulators and energy management solutions.'},
    'abc-transformers': {'name': 'ABC Transformers',   'img': 'abc-transformers.png', 'color': '#e67e22', 'desc': 'ABC Transformers is a leading Indian manufacturer of high-quality distribution and power transformers serving utility, industrial and commercial sectors.', 'products': 'Distribution transformers, power transformers, dry-type transformers and custom transformer solutions.'},
    'sahara-transformers': {'name': 'Sahara Transformers', 'img': 'sahara-transformers.png', 'color': '#16a085', 'desc': 'Sahara Transformers is a trusted manufacturer providing reliable transformer solutions for power distribution and industrial applications across India.', 'products': 'Distribution transformers, power transformers, isolation transformers and auto transformers.'},
    'upshine':       {'name': 'Upshine Lighting',      'img': 'upshine.png',     'color': '#f39c12', 'desc': 'Upshine is a professional LED lighting manufacturer offering high-quality, energy-efficient luminaires for commercial, industrial and architectural applications worldwide.', 'products': 'LED downlights, panel lights, high bay lights, track lights, flood lights and architectural lighting.'},
    'passun':        {'name': 'Passun Lighting',       'img': 'passun.png',      'color': '#8e44ad', 'desc': 'Passun Lighting is a specialist in outdoor and street lighting solutions, providing durable and energy-efficient LED luminaires for infrastructure and urban environments.', 'products': 'LED street lights, flood lights, solar street lights, area lights and outdoor luminaires.'},
    'enrich':        {'name': 'Enrich',                'img': 'enrich.png',      'color': '#27ae60', 'desc': 'Enrich is a growing brand in electrical components and accessories, providing reliable products for installation and distribution applications.', 'products': 'Electrical accessories, wiring components, connectors and distribution equipment.'},
    'joint-mask':    {'name': 'Joint Mask Company',    'img': 'joint-mask.png',  'color': '#2980b9', 'desc': 'Joint Mask Company specialises in cable jointing and insulation solutions, providing essential products for power cable installation and maintenance.', 'products': 'Cable joint kits, heat shrink products, cold shrink terminations, insulating tapes and cable accessories.'},
}

# ── ROUTES ────────────────────────────────────────────────────────────────────

@app.route('/')
def home():
    featured_products = {k: PRODUCTS[k] for k in ['cables-wires', 'switchgear', 'light-fittings', 'plumbing-accessories', 'power-protection', 'cable-management', 'security-fire', 'bespoke']}
    return render_template('index.html', featured_products=featured_products, brands=BRANDS, phone=PHONE_DISPLAY, phone_raw=PHONE, whatsapp=WHATSAPP_NUM, email=CONTACT_EMAIL)

@app.route('/products')
def products():
    return render_template('products.html', products=PRODUCTS, phone=PHONE_DISPLAY, phone_raw=PHONE, whatsapp=WHATSAPP_NUM, email=CONTACT_EMAIL)

@app.route('/products/<slug>')
def product_detail(slug):
    product = PRODUCTS.get(slug)
    if not product:
        return redirect(url_for('products'))
    return render_template('product_detail.html', product=product, slug=slug, phone=PHONE_DISPLAY, phone_raw=PHONE, whatsapp=WHATSAPP_NUM, email=CONTACT_EMAIL)

@app.route('/brands')
def brands():
    return render_template('brands.html', brands=BRANDS, phone=PHONE_DISPLAY, phone_raw=PHONE, whatsapp=WHATSAPP_NUM, email=CONTACT_EMAIL)

@app.route('/brands/<slug>')
def brand_detail(slug):
    brand = BRANDS.get(slug)
    if not brand:
        return redirect(url_for('brands'))
    return render_template('brand_detail.html', brand=brand, slug=slug, phone=PHONE_DISPLAY, phone_raw=PHONE, whatsapp=WHATSAPP_NUM, email=CONTACT_EMAIL)

@app.route('/about')
def about():
    return render_template('about.html', phone=PHONE_DISPLAY, phone_raw=PHONE, whatsapp=WHATSAPP_NUM, email=CONTACT_EMAIL)

@app.route('/customer-service')
def customer_service():
    return render_template('customer_service.html', phone=PHONE_DISPLAY, phone_raw=PHONE, whatsapp=WHATSAPP_NUM, email=CONTACT_EMAIL)

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    submitted = False
    if request.method == 'POST':
        submitted = True
    return render_template('contact.html', submitted=submitted, phone=PHONE_DISPLAY, phone_raw=PHONE, whatsapp=WHATSAPP_NUM, email=CONTACT_EMAIL)

# ── API: contact form submission ──────────────────────────────────────────────

@app.route('/api/enquiry', methods=['POST'])
def api_enquiry():
    data = request.get_json()
    name    = data.get('name', '')
    company = data.get('company', '')
    email   = data.get('email', '')
    phone   = data.get('phone', '')
    interest= data.get('interest', '')
    message = data.get('message', '')

    body = f"""New enquiry from A Square Solutions website:

Name:     {name}
Company:  {company}
Email:    {email}
Phone:    {phone}
Interest: {interest}

Message:
{message}
"""
    try:
        msg = MIMEMultipart()
        msg['From']    = CONTACT_EMAIL
        msg['To']      = CONTACT_EMAIL
        msg['Subject'] = f"Website Enquiry from {name} – {interest or 'General'}"
        msg['Reply-To'] = email
        msg.attach(MIMEText(body, 'plain'))
        print("Enquiry received:", data)
    except Exception as e:
        print("Email error:", e)

    return jsonify({'status': 'ok', 'message': 'Enquiry received. We will respond within 24 hours.'})

if __name__ == '__main__':
    app.run(debug=True)