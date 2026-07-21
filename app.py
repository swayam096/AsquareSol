from flask import Flask, render_template, request, jsonify, redirect, url_for
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from markupsafe import Markup, escape

app = Flask(__name__)

# ── CONFIG ────────────────────────────────────────────────────────────────────
CONTACT_EMAIL = "info@asquaresol.com"
PHONE         = "+919321556059"
PHONE_DISPLAY = "+91 9321556059"
WHATSAPP_NUM  = "919321556059"

# ── TEMPLATE FILTERS ──────────────────────────────────────────────────────────
# Converts \n line breaks in text (e.g. product descriptions) into real <br> tags,
# so numbered points like "1. ..." don't run together with the next line.
# The text itself is escaped first, so it's still safe to render with | safe.
@app.template_filter('nl2br')
def nl2br(value):
    if value is None:
        return ''
    escaped = escape(str(value))
    return Markup(escaped.replace('\n', Markup('<br>\n')))

# ── DATA ─────────────────────────────────────────────────────────────────────

PRODUCTS = {
    'cables-wires': {
        'title': 'Cables,Wires & Accesories', 'icon': '🔌',
        'imgs': ['cables-wires.jpg', 'cables-wires-2.jpg', 'cables-wires-3.jpg', 'cables-wires-4.jpg', 'cables-wires-5.jpg', 'cables-wires-6.jpg'],
        'img': 'cables-wires.jpg',
        'sub': 'Full range of LT, HT, ELV and EHV cables',
        'desc': (
            "Our Product Portfolio\n\n"
            "1. Wires & Flexible Cables\n"
            "- Building House Wires: Engineered for maximum safety, high conductivity, and fire retardancy in residential and commercial spaces.\n"
            "- Single & Multicore Flexible Cables: Highly versatile cables designed for complex wiring layouts, machinery, and appliances.\n\n"
            "2. Power & Distribution Cables\n"
            "- LT (Low Tension) Power & Control Cables: Reliable power transmission and control mechanisms for industrial setups.\n"
            "- HT (High Tension) Power Cables: Built to withstand high-voltage distribution networks safely.\n"
            "- EHV (Extra High Voltage) Cables: Engineered for heavy-duty power grids and large-scale infrastructure projects.\n\n"
            "3. Specialized & Industrial Cables\n"
            "- Instrumentation Cables: Designed for error-free signal transmission in process control and data acquisition systems.\n"
            "- Communication, DATA & Solar Cables: High-bandwidth data cables and weather-resistant wiring optimized for solar power systems.\n"
            "- Fire Survival Cables: Highly resilient, circuit-integrity cables designed to operate safely even under extreme fire conditions.\n"
            "- Welding Cables: Heavy-duty, flexible cables built to resist oils, chemicals, and mechanical wear in demanding welding environments.\n\n"
            "4. Cable Jointing, Terminations & Accessories\n"
            "- HT & LT Cable Jointing Kits: Complete solutions to ensure seamless and secure straight-through cable connections.\n"
            "- Heat Shrink & Cold Shrink Termination Kits: Advanced environmental sealing and electrical insulation for indoor and outdoor cable terminations.\n"
            "- Lugs & Glands: Precision-engineered termination components ensuring tight, secure, and moisture-proof connections.\n"
            "- Waterproof & Insulating Tapes: Professional-grade tapes for robust electrical insulation and moisture protection.\n\n"
            "Why Choose A Square Solutions?\n"
            "We combine an extensive, top-tier product inventory with deeply competitive sourcing to serve as your "
            "ultimate, end-to-end partner for electrical infrastructure. Whether you are executing a large industrial "
            "project or sourcing for commercial developments, we deliver the quality your operations depend on."
        ),
        'items': ['Building House Wires', 'Single and Multicore Flexible Cables', 'LT Power & Control Cables', 'HT Power Cables', 'EHV Cables', 'Instrumentation Cables', 'Communication, DATA & Solar Cables', 'Fire Survival Cables', 'Welding Cables', 'HT & LT Cable Jointing Kits', 'Heat Shrink & Cold Shrink Termination Kits', 'Waterproof & Insulating Tapes', 'Lugs & Glands']
    },
    'light-fittings': {
        'title': 'Light Fittings & Luminaires', 'icon': '💡',
        'imgs': ['light-fittings.jpg', 'lighting-control.jpg', 'lamps.jpg', 'solar-led.jpg', 'light-fittings1.jpg'],
        'img': 'light-fittings.jpg',
        'sub': 'Domestic, commercial, industrial lighting, controls and solar LED',
        'desc': (
            "A Square Solutions delivers an expansive range of premium luminaires and advanced lighting "
            "technologies engineered for any environment - from high-end domestic interiors and modern "
            "corporate offices to rugged, large-scale industrial spaces. We partner with globally recognized "
            "lighting pioneers - including Philips, Wipro, Upshine, Passun, Euleep, Enrich, Hondel, and more - "
            "to provide cutting-edge architectural, commercial, and solar lighting solutions.\n\n"
            "Our Product Portfolio\n\n"
            "1. Architectural & General Luminaires\n"
            "- Domestic & Commercial Luminaires: Sleek, high-performance fixtures tailored for offices, retail establishments, and modern residences.\n"
            "- Panel Lights, Downlights & Spotlights: Clean, recessed, and surface-mounted directional lighting for uniform ambient coverage or focused accent lighting.\n"
            "- Decorative LED Light Fittings & Pendants: High-aesthetic statement pieces and hanging fixtures designed to elevate interior architecture.\n\n"
            "2. Industrial & Outdoor Infrastructure Lighting\n"
            "- Industrial Luminaires: Robust, high-durability fixtures built to withstand harsh, demanding factory and warehouse environments.\n"
            "- High Bay Lights: Powerful, engineered overhead lighting optimized for high-ceiling facilities and distribution hubs.\n"
            "- Flood Lights & Street Light Luminaires: Weatherproof, high-lumen outdoor fixtures for architectural facades, perimeter security, and municipal roadways.\n\n"
            "3. Intelligent Lighting Control & Automation\n"
            "- DALI Lighting Control Systems: Digital Addressable Lighting Interface architectures for centralized, programmable building light management.\n"
            "- Wireless & Smart Lighting Control: Next-generation IoT smart dimming and scheduling networks manageable via mobile or automation platforms.\n"
            "- Hardware Components: Premium dimmer switches, presence detectors (occupancy sensors), and reliable emergency conversion kits for safety compliance.\n\n"
            "4. Sustainable Solar Lighting Solutions\n"
            "- Solar PV Panels: High-efficiency Monocrystalline and Polycrystalline solar modules built for reliable power generation.\n"
            "- Solar Street Lights: Available in seamless Integrated (All-in-One) designs or adaptable Split system configurations.\n"
            "- Solar Flood, Garden & Pathway Lights: Autonomous, weather-resistant outdoor fixtures powered entirely by renewable energy.\n"
            "- System Balance: Industrial-grade Solar Charge Controllers and Inverters to manage energy storage and power distribution efficiently.\n\n"
            "5. Lamps, Bulbs & Traditional Lighting Consumables\n"
            "- LED Retrofits: Energy-efficient LED GLS (general lighting service), Candle, and Fancy decorative lamps.\n"
            "- LED Linear Systems: Long-lasting LED tubes, surface battens, and integrated architectural panels.\n"
            "- Specialized Components & Legacy Lamps: High-quality CFL, Halogen, HID (High-Intensity Discharge) lamps, along with matching electrical drivers and stabilized power supplies.\n\n"
            "Smart Efficiency, Engineered for Scale\n"
            "At A Square Solutions, we don't just supply products; we help you optimize your energy footprint. "
            "By combining state-of-the-art LED luminaires with intelligent controls and automated solar solutions, "
            "we help commercial and industrial clients reduce operating costs while maintaining peak lighting performance."
        ),
        'items': ['Domestic & Commercial Luminaires', 'Industrial Luminaires', 'Flood Light & Street Light Luminaires', 'Decorative LED Light Fittings & Pendants', 'All Types of Lamps, Drivers & Power Supplies', 'Emergency Kits', 'High Bay Lights', 'Panel Lights', 'Downlights & Spotlights', 'Dimmer Switches & Presence Detectors', 'DALI Lighting Control Systems', 'Wireless & Smart Lighting Control', 'LED GLS, Candle & Fancy Lamps', 'LED Tubes, Battens & Panels', 'CFL, Halogen & HID Lamps', 'Solar PV Panels (Mono & Poly)', 'Solar Street Lights (Integrated & Split)', 'Solar Garden & Pathway Lights', 'Solar Flood Lights', 'Solar Charge Controllers & Inverters']
    },
    'wiring-accessories': {
        'title': 'Wiring Accessories', 'icon': '🔧',
        'imgs': ['wiring-accessories.jpg', 'wiring-accessories-2.jpg', 'wiring-accessories-5.jpg', 'wiring-accessories-6.jpg', 'wiring-accessories-7.jpg'],
        'img': 'wiring-accessories.jpg',
        'sub': 'Modular, industrial and flame-proof accessories',
        'desc': (
            "At A Square Solutions, we supply an exhaustive range of high-quality wiring accessories engineered "
            "to secure, connect, and manage electrical infrastructure. Our portfolio scales across all installation "
            "environments - spanning elegant, high-performance modular units for modern interiors to ruggedized, "
            "heavy-duty fittings designed for volatile industrial zones. By sourcing from trusted, certified "
            "manufacturers, we ensure that every box, conduit, and switch delivers absolute structural integrity, "
            "strict safety compliance, and long-term operational reliability.\n\n"
            "Our Product Portfolio\n\n"
            "1. Environmental & Specialized Wiring Accessories\n"
            "- Modular Wiring Accessories: High-end, aesthetically versatile switches, sockets, and plates designed for modern residential and corporate office interiors.\n"
            "- Industrial Wiring Accessories: Heavy-duty plugs, sockets, and interlocks engineered to withstand mechanical wear, moisture, and dust penetration.\n"
            "- Flame & Explosion-Proof Accessories: Specialized, certified containment fittings designed to operate safely in hazardous, volatile environments (petrochemical, mining, and industrial processing plants).\n\n"
            "2. Enclosures, Junctions & Cable Management\n"
            "- Adaptor & Junction Boxes: Robust metallic and non-metallic enclosures designed to safely shield, split, and protect vital wire connections.\n"
            "- Floor Boxes: Flush-mount, high-load floor containment units providing clean, safe power and data access points in open-plan commercial layouts.\n"
            "- PVC & GI Conduits and Accessories: Comprehensive cable protection systems, including high-impact PVC piping and heavy-gauge Galvanized Iron (GI) conduits, complete with bends, couplings, and saddles.\n\n"
            "3. Power Control, Switchgear & Connection Systems\n"
            "- Manual & Automatic Transfer Switches (ATS): Reliable power transitions between main utilities and backup generators to ensure uninterrupted operational continuity.\n"
            "- Change Over Switches: Industrial-grade mechanical switches engineered for safe, high-load electrical source selection.\n"
            "- Low Voltage Apparatus & Connectors: Premium terminal blocks, busbars, and heavy-duty connectors ensuring optimal electrical conductivity and low-resistance termination points.\n\n"
            "The Backbone of Electrical Safety\n"
            "Even the most advanced electrical systems rely on the integrity of their containment and control "
            "accessories. A Square Solutions provides the specialized, field-tested components required to guarantee "
            "that your electrical distribution network remains completely safe, neatly organized, and fully "
            "compliant with international engineering standards."
        ),
        'items': ['Modular Wiring Accessories', 'Industrial Wiring Accessories', 'Flame and Explosion Proof Accessories', 'Adaptor Boxes', 'Floor Boxes', 'Junction Boxes', 'PVC & GI Conduits and Accessories', 'Low Voltage Apparatus & Connectors', 'Manual & Automatic Transfer Switches', 'Change Over Switches']
    },
    'cable-management': {
        'title': 'Cable Management & Accesories', 'icon': '🏗️',
        'imgs': ['cable-trays.jpg', 'steel-trunking.jpg', 'pvc-trunking.jpg', 'cable-1.jpg', 'cable-2.jpg', 'cable-3.jpg', 'cable-4.jpg'],
        'img': 'cable-trays.jpg',
        'sub': 'Cable trays, conduits, steel & PVC trunking systems',
        'desc': (
            "At A Square Solutions, we provide robust, heavy-duty routing and structural containment systems "
            "designed to organize, protect, and support electrical infrastructure. Our manufacturing partners' "
            "inventory accommodates large-scale industrial plants, infrastructure developments, commercial "
            "complexes, and high-density data spaces. Engineered to streamline installation workflows, prevent "
            "mechanical damage, and optimize cable longevity, our pathways adhere strictly to international "
            "safety and loading benchmarks.\n\n"
            "Our Product Portfolio\n\n"
            "1. Heavy-Duty Support Systems & Structural Framing\n"
            "- Cable Ladder Systems: Ultimate structural strength designs engineered to carry high-volume, large-diameter power distribution cables over long spans.\n"
            "- Cable Trays: Adaptable, continuous support systems optimized for organized routing of low-voltage power, instrumentation, and communication lines.\n"
            "- Cable Trunking: High-durability, corrosion-resistant containment enclosures designed to shield electrical systems in standard commercial and industrial zones.\n"
            "- Supports, Structures & Clamps: Engineering-grade channel networks, cantilever arms, and structural brackets built to anchor distribution pathways to ceilings, walls, or floors securely.\n\n"
            "2. Commercial, Dado & Architectural Containment\n"
            "- Dado & Skirting Trunking: Premium perimeter routing systems that blend cleanly along walls and baseboards, bringing organized power and data outlets right to individual desk workspaces.\n"
            "- Compartment & Maxi Trunking: Multi-channel containment networks built to isolate power and high-speed data streams safely within the same trunking run, preventing signal crosstalk.\n"
            "- PVC Mini & Maxi Trunking: Lightweight, easy-to-install surface routing solutions optimized for quick office fit-outs and residential modifications.\n\n"
            "3. Conduit Systems, Fittings & System Hardware\n"
            "- GI & PVC Conduits (Flexible & Rigid): Full-gauge Galvanized Iron (GI) and high-impact PVC piping designed for concealed or exposed cable routing under structural stress.\n"
            "- Conduit & Route Fittings: A complete matrix of system components including inspection bends, elbows, couplers, tees, and specialized conduit accessories to ensure effortless pathway changes in direction.\n"
            "- System Hardware & Fasteners: Comprehensive high-grade anchoring inventory, including clips, saddles, specialized fixings, bolts, and heavy-duty structural hardware for dependable load bearing.\n\n"
            "Built for Integrity. Engineered for Safety.\n"
            "Proper cable organization directly correlates with faster troubleshooting, cooler running temperatures, "
            "and absolute building safety. A Square Solutions delivers the structural backbone necessary to handle "
            "massive infrastructure loads while presenting a clean, safe, and professional finish to your facility's layout."
        ),
        'items': ['Cable Ladder Systems', 'Cable Trays', 'GI & PVC Conduits', 'Conduit Accessories', 'Supports, Structures & Clamps', 'Pre-galvanised Steel Trunking', 'Powder-coated Steel Trunking', 'Dado & Skirting Trunking', 'Compartment Trunking', 'Maxi Trunking', 'PVC Mini & Maxi Trunking', 'Flexible & Rigid PVC Conduit', 'Inspection Bends & Elbows', 'Clips, Saddles & Fixings', 'Couplers, Bends & Tees', 'Hardware & Fasteners']
    },
    'transformers-avr': {
        'title': 'Transformers & AVR', 'icon': '🔁',
        'imgs': ['transformers-avr.jpg', 'transformers-avr-2.jpg', 'transformers-avr-3.jpg', 'transformers-avr-4.jpg', 'transformers-avr-5.jpg'],
        'img': 'transformers-avr.jpg',
        'sub': 'Power, distribution transformers and automatic voltage regulators',
        'desc': 'A Square Solutions supplies a complete range of transformers and automatic voltage regulators for utility, industrial and commercial power applications, sourced from established manufacturers for reliable long-term performance.',
        'items': ['Power Transformers', 'Distribution Transformers', 'Dry-Type Transformers', 'Oil-Filled Transformers', 'Isolation Transformers', 'Auto Transformers', 'Automatic Voltage Regulators (AVR)', 'Servo Stabilizers', 'Transformer Monitoring Systems']
    },
    'switchgear': {
        'title': 'Switchgear Distribution', 'icon': '⚙️',
        'imgs': ['switchgear.jpg', 'switchgear-2.jpg', 'switchgear-3.jpg', 'switchgear-4.jpg', 'switchgear-5.jpg', 'switchgear-6.jpg', 'switchgear-7.jpg', 'switchgear-8.jpg'],
        'img': 'switchgear.jpg',
        'sub': 'HT/LT switchgear, ACB, MCCB, MCB and VCB panels',
        'desc': (
            "At A Square Solutions, we supply a comprehensive range of high-voltage, medium-voltage, and "
            "low-voltage electrical distribution equipment engineered to ensure continuous, safe, and efficient "
            "power delivery. Our portfolio serves large-scale infrastructure projects, heavy industrial plants, "
            "commercial grids, and utility networks. By sourcing exclusively from leading global manufacturers, "
            "we guarantee that our switchgear and power management systems offer maximum operational reliability, "
            "advanced fault protection, and strict compliance with international engineering standards.\n\n"
            "Our Product Portfolio\n\n"
            "1. Medium & High Tension (HT) Infrastructure\n"
            "- HT Panels: Heavy-duty, metal-clad switchgear assemblies engineered to control, protect, and isolate electrical equipment in high-voltage distribution networks.\n"
            "- HT Ring Main Units (RMU): Compact, gas-insulated or air-insulated switchgear solutions designed for ring distribution networks, offering enhanced power reliability and effortless grid maintenance.\n\n"
            "2. LV Panels & Custom Power Distribution\n"
            "- LV (Low Voltage) Panels: Robust main power control centers designed for safe electrical distribution, motor control, and reliable circuit shielding across commercial and industrial facilities.\n"
            "- Feeder Pillars: Weatherproof, outdoor-rated distribution enclosures built to safely branch localized underground power networks to secondary circuits.\n"
            "- Busbar Trunking Systems (BBT): Modern, space-saving power distribution pathways designed to replace bulky, traditional cable runs with highly efficient, low-loss sandwich busbars.\n\n"
            "3. Protection, Control & Power Quality Systems\n"
            "- Control Relay Panels (CRP): Highly specialized control networks equipped with advanced protection relays, meters, and signaling devices to monitor and safeguard remote power lines, transformers, and substation equipment.\n"
            "- APFC (Automatic Power Factor Correction) Panels: Smart capacitor panels that automatically monitor and correct power factor lags, drastically reducing energy utility penalties and boosting overall electrical efficiency.\n"
            "- Metering Panels: High-accuracy utility and sub-metering panel assemblies designed for precise, real-time energy monitoring, data collection, and billing integration.\n\n"
            "Power Continuity, Engineered Without Compromise\n"
            "From the high-voltage intake down to secondary localized feeder pillars, your facility's operational "
            "safety depends on robust switchgear. A Square Solutions delivers the precision-engineered infrastructure "
            "required to protect valuable equipment, mitigate faults instantly, and maintain absolute uptime for "
            "your critical systems."
        ),
        'items': ['Air Circuit Breakers (ACB)', 'Moulded Case Circuit Breakers (MCCB)', 'Miniature Circuit Breakers (MCB)', 'Residual Current Devices (RCCB/RCBO)', 'Vacuum Circuit Breakers (VCB)', 'Distribution Boards & Panels', 'Busbar Trunking Systems', 'HT Ring Main Units (RMU)', 'Power & Distribution Transformers', 'Metering Panels & Energy Meters']
    },
    'circuit-protection': {
        'title': 'Circuit Protection', 'icon': '🛡️',
        'imgs': ['circuit-protection.jpg', 'circuit-protection-2.jpg', 'circuit-protection-3.jpg', 'circuit-protection-4.jpg', 'circuit-protection-5.jpg', 'circuit-protection-6.jpg', 'circuit-protection-7.jpg'],
        'img': 'circuit-protection.jpg',
        'sub': 'MCBs, RCCBs, fuses and surge protection',
        'desc': (
            "At A Square Solutions, we offer comprehensive, high-performance circuit protection solutions designed "
            "to safeguard all tiers of electrical infrastructure - from residential consumer units to complex "
            "industrial distribution systems. Engineered for maximum reliability, safety, and compliance, our "
            "product lineup ensures uninterrupted power continuity and robust equipment protection.\n\n"
            "1. Primary Power & Circuit Interruption\n"
            "Heavy-duty and compact interrupters designed to handle overload and short-circuit currents safely.\n"
            "- Vacuum Circuit Breakers (VCB) & Air Circuit Breakers (ACB): Robust protection for high-current industrial and main distribution networks.\n"
            "- Miniature Circuit Breakers (MCB): Reliable overcurrent and short-circuit protection for commercial and domestic applications.\n\n"
            "2. Residual Current & Life Safety\n"
            "Advanced shock and leakage protection to safeguard personnel and prevent electrical fires.\n"
            "- Residual Current Circuit Breakers (RCCB): Dedicated detection and interruption of earth leakage currents.\n"
            "- RCBO Combined Units: Integrated, space-saving protection combining the benefits of both an MCB and an RCCB in a single device.\n\n"
            "3. Enclosures & Traditional Fuse Gear\n"
            "Sturdy power distribution hubs and traditional, time-tested fault isolation components.\n"
            "- Consumer Units & Distribution Boards: Sleek, compliant, and easy-to-install distribution boards for modern residential and commercial settings.\n"
            "- Fuse Gear & Switch Fuses: Heavy-duty isolation switches designed for safe load-break operations.\n"
            "- HRC Fuses & Fuse Bases: High Rupturing Capacity fuses providing high-speed clearing of severe short-circuit faults.\n\n"
            "4. Surge & Voltage Monitoring Systems\n"
            "Proactive safeguarding against grid instability, atmospheric disturbances, and phase anomalies.\n"
            "- Surge Protection Devices (SPD): Defense against transient voltage spikes and lightning surges.\n"
            "- Overvoltage Protection: Continuous voltage monitoring to shield sensitive electronics from prolonged overvoltage conditions.\n"
            "- Phase Failure Relays: Critical monitoring to prevent motor burnout caused by phase loss or asymmetry.\n"
            "- Earth Leakage Relays: Precision monitoring for early detection of insulation degradation in industrial machinery.\n\n"
            "Engineered for Reliability\n"
            "All of our circuit protection components strictly comply with international safety standards, ensuring "
            "your assets, operations, and personnel remain fully protected under all load conditions."
        ),
        'items': ['Miniature Circuit Breakers (MCB)', 'Residual Current Circuit Breakers (RCCB)', 'RCBO Combined Units', 'Consumer Units & Boards', 'Fuse Gear & Switch Fuses', 'HRC Fuses & Fuse Bases', 'Surge Protection Devices (SPD)', 'Overvoltage Protection', 'Phase Failure Relays', 'Earth Leakage Relays']
    },
    'plumbing-accessories': {
        'title': 'Plumbing Accessories', 'icon': '🚰',
        'imgs': ['plumbing-accessories.jpg', 'plumbing-accessories-2.jpg', 'plumbing-accessories-3.jpg'],
        'img': 'plumbing-accessories.jpg',
        'sub': 'Pipes, fittings, valves and plumbing hardware for MEP projects',
        'desc': (
            "A Square Solutions supplies a full range of premium plumbing pipes, fittings, valves, and hardware "
            "engineered for residential, commercial, and industrial projects. Sourced exclusively from trusted, "
            "world-class manufacturers, our product portfolio is selected to ensure maximum mechanical durability, "
            "leak-free longevity, and strict regulatory code compliance across all fluid networks.\n\n"
            "1. Core Piping & Infrastructure\n"
            "High-durability conduit lines designed for reliable distribution of domestic water, industrial "
            "chemicals, and structural fluids.\n"
            "- CPVC & PVC Pipes: Lightweight, corrosion-resistant, and scale-proof piping optimized for hot and cold potable water distribution as well as chemical drainage.\n"
            "- GI & MS Pipes: Heavy-duty Galvanized Iron (GI) and Mild Steel (MS) pipes engineered for high-pressure applications, structural fluid loops, and industrial fire protection networks.\n\n"
            "2. Precision Flow Control & Regulation\n"
            "Industrial-grade valves and monitoring hardware built to handle varying system velocities, isolate "
            "media, and manage pressure zones.\n"
            "- Ball Valves & Gate Valves: Reliable inline isolation hardware providing clean flow disruption and low pressure drops for standard maintenance shut-offs.\n"
            "- Check & Non-Return Valves: Automatic direction-control valves engineered to eliminate backflow and safeguard upstream pumping infrastructure.\n"
            "- Butterfly Valves: Compact, quarter-turn throttling and isolation valves ideal for high-volume, space-constrained industrial fluid control.\n"
            "- Solenoid Valves: Electromechanically controlled valves for automated, remote orchestration of fluid flow within smart building or process loops.\n"
            "- Pressure Reducing Valves (PRV): Downstream regulation devices that maintain stable system pressures, protecting pipe networks and terminal fixtures from hydraulic shock.\n"
            "- Water Meters: High-accuracy volumetric and velocity meters designed for precise consumption tracking in commercial and residential utility billing.\n\n"
            "3. Filtration, Connections & Storage\n"
            "Essential auxiliary infrastructure to purify, channel, and store water assets safely.\n"
            "- Strainers & Filters: Heavy-duty inline debris management components designed to trap particulate matter and protect downstream valves and instruments.\n"
            "- Flexible Hoses & Connectors: High-flexibility, braided containment hoses engineered to absorb vibration and bridge misaligned structural terminals safely.\n"
            "- Water Tanks & Accessories: High-capacity, food-grade storage vessels and accompanying float switches, vents, and level indicators.\n"
            "- Sanitary Fittings: Polished, compliant fixtures and connectors tailored for clean residential and commercial restroom installations.\n\n"
            "4. Installation Hardware & Consumables\n"
            "Professional-grade mounting supports and chemical sealants ensuring rigid structural integrity and zero-leak joins.\n"
            "- Pipe Clamps & Supports: Heavy-duty hangers, brackets, and dampening guide clamps engineered to anchor piping networks securely to walls, ceilings, and structural steel.\n"
            "- Pipe Fittings & Couplers: Tees, elbows, reducers, and unions providing precise path transitions across diverse material transitions.\n"
            "- Plumbing Sealants & Tapes: Industrial-grade thread sealants, solvent cements, and PTFE tapes engineered to withstand chemical exposure, thermal expansion, and extreme pressures.\n\n"
            "The A Square Solutions Advantage\n"
            "- Uncompromising Code Compliance: We deliver only fully certified, code-compliant materials that ensure your project passes strict building and environmental inspections effortlessly.\n"
            "- Industrial-to-Domestic Versatility: Our robust supply network handles everything from high-volume bulk orders for commercial complexes to specialized industrial piping specifications.\n"
            "- Enduring Durability: By partnering with leading manufacturers, our components provide superior resistance to corrosion, scaling, and pressure variances, minimizing long-term structural maintenance costs."
        ),
        'items': ['CPVC & PVC Pipes', 'GI & MS Pipes', 'Pipe Fittings & Couplers', 'Ball Valves & Gate Valves', 'Check & Non-Return Valves', 'Butterfly Valves', 'Solenoid Valves', 'Water Meters', 'Pressure Reducing Valves', 'Strainers & Filters', 'Flexible Hoses & Connectors', 'Water Tanks & Accessories', 'Sanitary Fittings', 'Pipe Clamps & Supports', 'Plumbing Sealants & Tapes']
    },
    'power-protection': {
        'title': 'Power Protection', 'icon': '🔋',
        'imgs': ['power-protection.jpg', 'power-protection-2.jpg', 'power-protection-3.jpg', 'power-protection-4.jpg', 'power-protection-5.jpg', 'power-protection-6.jpg', 'power-protection-7.jpg', 'power-protection-8.jpg'],
        'img': 'power-protection.jpg',
        'sub': 'UPS, AVR, inverters and battery solutions',
        'desc': (
            "At A Square Solutions, we provide reliable, end-to-end power protection solutions engineered to "
            "guarantee the absolute continuity of critical operations. From compact backup systems for small "
            "offices to utility-scale power protection networks for mission-critical data centers, our systems "
            "safeguard against blackouts, voltage fluctuations, and catastrophic downtime.\n\n"
            "1. Uninterruptible Power Systems (UPS)\n"
            "Continuous power delivery configurations designed to shield critical loads from any utility grid anomalies.\n"
            "- Online UPS Systems: Double-conversion technology providing zero transfer time and pure sine-wave output for highly sensitive IT and medical equipment.\n"
            "- Offline UPS Systems: Cost-effective, energy-efficient backup power ideal for non-critical workstations and peripheral devices.\n"
            "- 1-Phase & 3-Phase Inverters: Versatile power conversion systems engineered for seamless emergency power transitions across residential, commercial, and industrial setups.\n\n"
            "2. Next-Generation Energy Storage\n"
            "Advanced, high-density storage technologies tailored for maximum runtime reliability and longevity.\n"
            "- Lithium-Ion Batteries: High-efficiency, fast-charging storage with a minimal physical footprint and a superior thermal cycle life.\n"
            "- Lead-Acid Batteries: Time-tested, deeply reliable valve-regulated (VRLA) batteries optimized for traditional standby power applications.\n"
            "- Super Capacitor Battery Banks: Ultra-fast charging, high-discharge storage designed for instantaneous power injection and maintenance-free longevity in harsh environments.\n\n"
            "3. Power Infrastructure & Control\n"
            "Control mechanisms engineered for safe grid isolation and emergency power switching.\n"
            "- Automatic Transfer Switches: Automatic and manual transfer systems that ensure smooth, safe power routing between the main grid and backup generator sets during a prolonged outage.\n\n"
            "Uncompromising Power Continuity\n"
            "Engineered to mitigate risk, our power protection ecosystem minimizes operational downtime, preserves "
            "critical data, and maximizes the operational lifespan of your infrastructure."
        ),
        'items': ['Uninterruptible Power Supplies (UPS)', 'Automatic Voltage Regulators (AVR)', '1-Phase & 3-Phase Inverters', 'Lead Acid Batteries', 'Lithium-Ion Batteries', 'Super Capacitor Battery Banks', 'Online UPS Systems', 'Offline UPS Systems', 'Generator Transfer Switches']
    },
    'lightning-protection': {
        'title': 'Lightning Protection & Earthing Accessories', 'icon': '⚡',
        'imgs': ['lightning-protection.jpg', 'lightning-protection-2.jpg', 'lightning-protection-3.jpg', 'lightning-protection-4.jpg', 'lightning-protection-5.jpg', 'lightning-protection-6.jpg', 'lightning-protection-7.jpg'],
        'img': 'lightning-protection.jpg',
        'sub': 'Complete earthing and lightning protection systems',
        'desc': (
            "At A Square Solutions, we provide comprehensive, high-reliability lightning protection and grounding "
            "solutions engineered to safeguard structures, critical equipment, and personnel from direct lightning "
            "strikes and transient electrical surges. Built to withstand demanding environmental conditions, our "
            "products ensure optimal conductivity, safety, and long-term compliance.\n\n"
            "Product Categories\n\n"
            "1. Air Termination & Interception Systems\n"
            "Advanced solutions engineered to intercept high-voltage atmospheric discharges safely before they reach structural elements.\n"
            "- Lightning Protection Systems (LPS): Fully integrated structural protection networks designed to channel lightning currents safely to the ground grid.\n"
            "- Early Streamer Emission (ESE) Air Terminals: Proactive, long-range protection systems providing a significantly wider radius of safety for expansive commercial and industrial roofs.\n\n"
            "2. Down Conductors & Grounding Infrastructure\n"
            "High-grade path components designed to safely direct and dissipate fault currents into the earth.\n"
            "- Aluminium & Copper Tapes: Superior-grade, highly flexible, and corrosion-resistant tapes serving as low-impedance conductors for structural cages and down paths.\n"
            "- Earth Rods & Clamps: High-strength, deep-driven rods and heavy-duty mechanical clamps built for robust, reliable connections beneath the surface.\n"
            "- Earthing Compound: Advanced backfill material formulated to lower soil resistance, improve moisture retention, and maintain stable grounding in rocky or dry terrains.\n"
            "- Earthing Material & Accessories: A comprehensive selection of installation-essential hardware, including connection housings, inspection pits, and link links.\n\n"
            "3. Internal Overvoltage Protection & Safety\n"
            "Secondary shielding engineered to eliminate equipment damage caused by rapid voltage fluctuations and inductive coupling.\n"
            "- Surge Protection Devices (SPD): In-line voltage clamping units that instantly isolate internal distribution panels from devastating electrical surges.\n"
            "- Bonding Equipment: Specialized electrical jumpers and clamps designed to maintain an equipotential field across all metallic utilities, preventing dangerous side-flashes.\n\n"
            "4. Engineering & Site Support\n"
            "- Lightning Risk Assessment: Highly technical, criteria-driven hazard evaluations used to calculate structural exposure and determine the exact class of protection required by modern safety codes.\n\n"
            "Why Choose A Square Solutions?\n"
            "- Premium Material Integrity: Sourced from manufacturers using high-purity copper, high-grade aluminum, and durable composites to prevent early corrosion and atmospheric degradation.\n"
            "- Industry Code Compliance: Engineered to align with stringent local and international safety standards, ensuring trouble-free site inspections and maximum liability protection.\n"
            "- End-to-End Support: From project-level hazard assessments to supplying specialized field accessories, we provide full-lifecycle grounding support."
        ),
        'items': ['Lightning Protection Systems', 'Early Streamer Emission (ESE) Air Terminals', 'Earthing Material & Accessories', 'Surge Protection Devices', 'Earthing Compound', 'Aluminium & Copper Tapes', 'Earth Rods & Clamps', 'Bonding Equipment', 'Lightning Risk Assessment']
    },
    'security-fire': {
        'title': 'Security & Fire Alarms', 'icon': '🔒',
        'imgs': ['security-fire.jpg', 'security-fire-2.jpg', 'security-fire-3.jpg', 'security-fire-4.jpg', 'security-fire-5.jpg', 'security-fire-6.jpg', 'security-fire-7.jpg', 'security-fire-8.jpg'],
        'img': 'security-fire.jpg',
        'sub': 'CCTV, access control, fire detection and PA systems',
        'desc': (
            "At A Square Solutions, we deliver integrated security and fire safety solutions tailored for "
            "commercial, industrial, and residential properties. Engineered to protect lives, secure physical "
            "assets, and maintain continuous regulatory compliance, our comprehensive hardware systems provide "
            "real-time situational awareness and rapid threat mitigation.\n\n"
            "Core Systems & Solutions\n\n"
            "1. Advanced Surveillance & Access Management\n"
            "Proactive solutions engineered to monitor property perimeters, regulate entry points, and verify personnel identity.\n"
            "- CCTV Systems & Cameras: High-definition IP surveillance cameras and network recording infrastructure providing around-the-clock visual clarity, threat detection, and remote asset monitoring.\n"
            "- Access Control Systems: Smart credentials, biometric readers, and localized administrative panels designed to restrict entry to authorized personnel and log movement across facilities.\n"
            "- Video Door Entry Systems: Secure, front-line audio-visual intercoms allowing resident or receptionist verification of visitors before granting facility clearance.\n\n"
            "2. Intrusion Detection & Asset Protection\n"
            "High-sensitivity systems optimized to detect unauthorized perimeter breaches and protect retail assets from loss.\n"
            "- Intrusion Detection Systems: Advanced control panels coupled with internal motion, glass-break, and vibration sensors to immediately flag unauthorized building access.\n"
            "- Perimeter Security Systems: Robust outdoor long-range barriers, photoelectric beams, and fence-line sensors built to neutralize security threats before they breach structural walls.\n"
            "- EAS Anti-Theft Systems: Electronic Article Surveillance antennas, tags, and deactivators designed for modern retail environments to prevent inventory shrinkage and deter shoplifting.\n\n"
            "3. Life Safety & Fire Mitigation\n"
            "Code-compliant detection and mass notification networks engineered for rapid evacuation and fire containment.\n"
            "- Fire Alarm Systems: Intelligent, addressable fire control panels serving as the core infrastructure for life safety monitoring and fire department dispatch logic.\n"
            "- Smoke & Heat Detectors: High-precision optical smoke chambers and thermal sensors designed to isolate smoldering fires and rapid temperature spikes early, minimizing false alarms.\n"
            "- Public Address (PA) Systems: High-intelligibility voice evacuation and acoustic notification systems engineered to direct building occupants safely during emergency crises.\n\n"
            "The Advantage of Our Integrated Ecosystem\n"
            "- Unified Safety & Protection: Seamless hardware interoperability allows video surveillance, access control checkpoints, and fire alarm systems to communicate under a single interface for unified emergency control.\n"
            "- Strict Regulatory Compliance: All components meet standard life safety guidelines and property protection certifications, facilitating straightforward site sign-offs and reduced insurance premiums.\n"
            "- Scale and Flexibility: Scalable architecture built to adapt to small residential complexes, high-rise office towers, or expansive manufacturing campuses."
        ),
        'items': ['CCTV Systems & Cameras', 'Access Control Systems', 'Intrusion Detection Systems', 'Fire Alarm Systems', 'Public Address (PA) Systems', 'EAS Anti-Theft Systems', 'Video Door Entry Systems', 'Perimeter Security Systems', 'Smoke & Heat Detectors']
    },
    'ventilation': {
        'title': 'Mechanical Equipment & Accessories', 'icon': '🌀',
        'imgs': ['ventilation.jpg', 'ventilation-2.jpg', 'ventilation-3.jpg'],
        'img': 'ventilation.jpg',
        'sub': 'HVAC, fans, ducting and air movement solutions',
        'desc': (
            "At A Square Solutions, we deliver complete, high-performance ventilation and air movement solutions "
            "engineered for residential, commercial, and industrial applications. Designed to meet modern "
            "environmental standards and building regulations, our mechanical systems guarantee energy-efficient "
            "thermal management, optimal indoor air quality (IAQ), and healthy, code-compliant indoor environments.\n\n"
            "1. Primary HVAC & Climate Control Infrastructure\n"
            "Advanced central and localized cooling and heating platforms built for precision temperature and humidity management.\n"
            "- HVAC Systems: Comprehensive, large-scale heating, ventilation, and air conditioning configurations tailored for institutional and industrial facilities.\n"
            "- Air Handling Units (AHU): Centralized modular chambers engineered to condition, filter, and circulate air efficiently throughout extensive duct networks.\n"
            "- Chillers & Precision Units: High-efficiency industrial chillers and close-control precision cooling units optimized for mission-critical environments like data centers and laboratories.\n"
            "- Split Air Conditioning Units: High-performance, low-noise localized cooling systems ideal for zoned commercial offices and residential spaces.\n\n"
            "2. Air Distribution & Containment Networks\n"
            "Precision-engineered routing infrastructure designed to deliver balanced airflow while safeguarding structural fire barriers.\n"
            "- Ducting Systems: Low-friction, structurally rigid air distribution networks optimized to minimize pressure drops and thermal loss.\n"
            "- Grills & Dampers: Variable architectural supply/return grills and balancing dampers designed for precise airflow modulation and directional control.\n"
            "- Fire Dampers: Crucial life-safety containment devices designed to automatically close and prevent the spread of flame and smoke through ductwork during an emergency.\n\n"
            "3. Mechanical Ventilation & Air Movement\n"
            "Industrial-grade fan units engineered for high-volume air exchange, moisture extraction, and localized exhaust profiling.\n"
            "- Axial Fans: High-volume, low-pressure air movement fans designed for straight-through ventilation, structural cooling, and radiator loops.\n"
            "- Centrifugal Fans: High-pressure, heavy-duty blowers engineered to push air through complex, high-resistance duct systems and industrial filtration lines.\n"
            "- Exhaust Fans: High-efficiency wall and ceiling-mounted extraction units designed for commercial restrooms, utility zones, and localized moisture control.\n"
            "- Kitchen Extract Systems: Heavy-duty, grease-rated extraction infrastructure engineered specifically to remove smoke, heat, and airborne grease from commercial culinary facilities.\n\n"
            "The Advantage of Our Mechanical Systems\n"
            "- Optimized Indoor Air Quality: Our systems actively regulate fresh air intake and filtration, significantly reducing airborne contaminants and optimizing occupant comfort.\n"
            "- High Thermal Efficiency: Built using next-generation compressor technologies and low-resistance aerodynamics, our equipment minimizes facility energy expenditure.\n"
            "- Rugged Mechanical Longevity: Sourced from industry-leading manufacturers to withstand continuous high-load duty cycles, reducing lifecycle maintenance overhead."
        ),
        'items': ['HVAC Systems', 'Split Air Conditioning Units', 'Chillers & Precision Units', 'Ducting Systems', 'Grills & Dampers', 'Fire Dampers', 'Axial Fans', 'Centrifugal Fans', 'Exhaust Fans', 'Kitchen Extract Systems', 'Air Handling Units (AHU)']
    },
    'generators': {
        'title': 'Generators', 'icon': '🔌',
        'imgs': ['generators.jpg', 'generators-2.jpg', 'generators-3.jpg', 'generators-4.jpg', 'generators-5.jpg', 'generators-6.jpg'],
        'img': 'generators.jpg',
        'sub': 'Diesel and gas generators for standby and prime power',
        'desc': (
            "At A Square Solutions, we supply high-performance power generation solutions optimized for standby, "
            "prime, and continuous power applications. Spanning a comprehensive range of kVA ratings, our systems "
            "provide absolute operational resilience, grid independence, and seamless power transition when "
            "runtime continuity matters most.\n\n"
            "Core Systems & Infrastructure\n\n"
            "1. Power Generation Units\n"
            "High-efficiency engine platforms designed for heavy-duty load demands and variable operational environments.\n"
            "- Diesel Generators: Highly robust, high-torque backup power units engineered for rapid start-up times and heavy industrial load cycling.\n"
            "- Gas Generators: Clean-burning, continuous-duty generation systems offering reduced emissions and optimized operational efficiency for urban or prime power installations.\n"
            "- Silent Canopy Generators: Sound-attenuated, weather-proof enclosed configurations engineered to meet strict municipal noise restrictions without sacrificing cooling efficiency.\n"
            "- Open Frame Generators: Heavy-duty, unenclosed structural sets ideal for installation inside dedicated plant rooms, custom enclosures, or industrial outbuildings.\n\n"
            "2. Power Control & Switchgear Infrastructure\n"
            "Advanced power routing and management systems engineered to ensure automated, safe grid isolation and multi-generator balancing.\n"
            "- Automatic Transfer Switches (ATS): Intelligent monitoring switches that instantly detect utility grid failure and command emergency power routing within seconds.\n"
            "- Generator Control Panels: Ergonomic digital interfaces providing real-time telemetry, protective diagnostics, and automated engine management.\n"
            "- Synchronisation Panels: Intelligent load-sharing systems engineered to parallel multiple generator units, optimizing fuel consumption and matching dynamically shifting peak demands.\n\n"
            "Why Choose Our Generation Solutions?\n"
            "- Tailored kVA Scaling: From compact commercial units to multi-megawatt synchronized industrial power plants, we customize packages to match exact operational footprints.\n"
            "- Maximum Runtime Integrity: Built with world-class components and rigorous assembly standards to guarantee instant activation during sudden utility grid failure.\n"
            "- End-to-End Delivery: We provide complete power lifecycle support, from initial load calculation and control system synchronization to long-term preventative maintenance."
        ),
        'items': ['Diesel Generators', 'Gas Generators', 'Silent Canopy Generators', 'Open Frame Generators', 'Automatic Transfer Switches (ATS)', 'Generator Control Panels', 'Synchronisation Panels', 'Load Banks', 'Generator Maintenance Services']
    },
    'bespoke': {
        'title': 'Bespoke Requirements', 'icon': '📋',
        'imgs': ['bespoke.jpg', 'bespoke-2.jpg', 'bespoke-3.jpg'],
        'img': 'bespoke.jpg',
        'sub': 'Custom procurement solutions for unique project needs',
        'desc': (
            "Every major project presents unique, highly specialized logistical and technical challenges. Our "
            "dedicated project management team specializes in mitigating procurement risk by sourcing hard-to-find "
            "components, managing high-volume supply chains, and orchestrating complex international trade "
            "operations with end-to-end documentation support. We bridge the gap between global manufacturers and "
            "your job site, ensuring seamless integration with your project timeline.\n\n"
            "1. Global Supply Chain & Sourcing Expertise\n"
            "Strategic sourcing and volume management designed to fulfill precise engineering specifications without compromise.\n"
            "- Specialised Product Sourcing: Leveraging an extensive global network to locate hard-to-find, obsolete, or custom-engineered components that standard distribution networks cannot supply.\n"
            "- Large Volume Procurement: Robust purchasing power and mill-direct relationships enabling us to scale production and secure highly competitive bulk pricing for mega-projects.\n"
            "- Value Engineering Advice: Consultative review of project submittals to identify cost-effective material alternatives, optimizing your budget without sacrificing performance, safety, or compliance.\n\n"
            "2. Technical Compliance & Quality Assurance\n"
            "Proactive verification protocols engineered to guarantee material integrity before products leave the factory floor.\n"
            "- Factory Inspection Coordination: Third-party or client-led manufacturing audits arranged directly at the source to verify production standards and dimensional accuracy.\n"
            "- Testing & Certification Support: Full management of independent laboratory testing, ensuring all materials arrive with verifiable Mill Test Certificates (MTC), international compliance stamps, and country-specific safety approvals.\n\n"
            "3. Advanced Logistics & Delivery Management\n"
            "Precision distribution frameworks built to streamline customs clearance, protect asset integrity, and align with onsite construction phases.\n"
            "- International Shipping & Documentation: Comprehensive export management, including localized customs clearance, tariff classification, Certificates of Origin, and complete maritime/air shipping documentation.\n"
            "- Consolidated Shipments: Strategic multi-vendor warehousing and freight consolidation designed to merge diverse product lines into single, highly efficient shipments, minimizing port fees and transport overhead.\n"
            "- Project-Specific Packaging: Heavy-duty, sea-freight optimized crating, vacuum-sealing, and moisture-resistant packaging tailored to shield sensitive equipment during long-transit shipping and outdoor site storage.\n"
            "- Just-In-Time (JIT) Delivery: Synchronized transport scheduling mapped precisely to your site milestones, reducing on-site inventory footprints and preventing material congestion.\n\n"
            "The Strategic Advantage of Our Bespoke Services\n"
            "- Single-Point Accountability: Eliminate the friction of managing multiple international vendors. We handle the entire supply lifecycle from initial factory quotation to final site delivery.\n"
            "- Risk Mitigation: Our rigorous compliance tracking and export documentation management virtually eliminate border delays, engineering non-compliance, and project downtime.\n"
            "- Agile Problem Solving: Whether your project demands customized product adaptations or accelerated emergency shipping timelines, our team is equipped to pivot dynamically to meet your goals."
        ),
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

@app.context_processor
def inject_products():
    return dict(nav_products=PRODUCTS)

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