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
        'desc': (
            "A Square Solutions supplies a complete, engineered range of transformers and automatic voltage "
            "regulation equipment designed to guarantee stable, reliable power delivery across utility, industrial, "
            "and commercial installations. Sourced from established, quality-certified manufacturers, our portfolio "
            "is built to handle demanding load profiles while protecting downstream equipment from voltage "
            "fluctuations and transmission losses.\n\n"
            "Our Product Portfolio\n\n"
            "1. Power & Distribution Transformers\n"
            "- Power Transformers: High-capacity units engineered for bulk power transmission and step-up/step-down conversion across utility and large industrial networks.\n"
            "- Distribution Transformers: Reliable, compact units designed to deliver the final stage of voltage conversion to commercial and residential consumers.\n\n"
            "2. Specialized Transformer Types\n"
            "- Dry-Type Transformers: Safe, low-maintenance, air-cooled units ideal for indoor installations, high-rise buildings, and fire-sensitive environments.\n"
            "- Oil-Filled Transformers: Oil-cooled units offering superior heat dissipation and long-term reliability for heavy-duty outdoor and industrial applications.\n"
            "- Isolation Transformers: Dedicated units that electrically separate circuits to eliminate noise, protect sensitive electronics, and enhance operator safety.\n"
            "- Auto Transformers: Single-winding, cost-effective units optimized for applications requiring modest voltage adjustment with minimal power loss.\n\n"
            "3. Voltage Regulation & Monitoring\n"
            "- Automatic Voltage Regulators (AVR): Intelligent regulation systems that continuously correct incoming voltage fluctuations to protect connected equipment.\n"
            "- Servo Stabilizers: Precision, motor-driven stabilizers delivering accurate voltage correction for sensitive industrial and commercial loads.\n"
            "- Transformer Monitoring Systems: Real-time condition-monitoring solutions that track temperature, load, and oil health to enable predictive maintenance and prevent unplanned downtime.\n\n"
            "Why Choose A Square Solutions?\n"
            "We partner with established manufacturers to deliver certified, code-compliant transformer and voltage "
            "regulation equipment, backed by technical support for sizing, specification, and long-term maintenance "
            "planning - ensuring your power infrastructure stays stable, efficient, and protected."
        ),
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
        'imgs': ['plumbing-accessories.jpg', 'plumbing-accessories-2.jpg', 'plumbing-accessories-3.jpg', 'plumbing-accessories-4.jpg', 'plumbing-accessories-5.jpg', 'plumbing-accessories-6.jpg'],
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

# Brand data sourced verbatim from Brand_Description.docx
BRANDS = {
    'schneider': {
        'name': 'Schneider Electric', 'img': 'schneider.png', 'color': '#3DCD58',
        'summary': "Schneider Electric is a global leader in energy technology and sustainability, offering power distribution, industrial automation, and secure power solutions. Key core product lines include circuit breakers, electrical switches, and variable speed drives.",
        'desc': (
            "Schneider Electric drives digital transformation by integrating energy management and automation. "
            "The company delivers efficient solutions for homes, buildings, data centers, infrastructure, and "
            "industries through safe, connected, and sustainable technologies."
        ),
        'categories': [
            ('Electrical Distribution', 'Miniature circuit breakers (MCBs), air circuit breakers (ACBs), switchboards, and enclosures.'),
            ('Industrial Automation & Control', 'Programmable logic controllers (PLCs), human-machine interfaces (HMIs), motor starters, and variable speed drives.'),
            ('Residential & Commercial Products', 'Modular light switches, electrical sockets, and smart home automation devices.'),
            ('Secure Power & Cooling', 'Uninterruptible power supplies (UPS) and data center infrastructure management systems via the APC brand.'),
        ],
        'products': "Miniature circuit breakers (MCBs), air circuit breakers (ACBs), switchboards, and enclosures; Programmable logic controllers (PLCs), human-machine interfaces (HMIs), motor starters, and variable speed drives; Modular light switches, electrical sockets, and smart home automation devices; Uninterruptible power supplies (UPS) and data center infrastructure management systems via the APC brand."
    },
    'siemens': {
        'name': 'Siemens', 'img': 'siemens.png', 'color': '#009999',
        'summary': "Siemens is a global technology powerhouse focusing on industry, infrastructure, and transport. Its core offerings include industrial automation systems, smart building infrastructure, and digital enterprise software.",
        'desc': (
            "Global Leader: Headquartered in Germany, Siemens pioneers technology that transforms the everyday, "
            "combining the real and digital worlds across manufacturing, energy, and infrastructure.\n"
            "Purpose-Driven: Focuses on resource efficiency, industrial digitalization, and sustainable urban living."
        ),
        'categories': [
            ('Industrial Automation & Drives', 'SIMATIC PLCs, industrial PCs, SINAMICS frequency converters, and motion control systems.'),
            ('Industrial Software', 'Product Lifecycle Management (PLM) via Teamcenter, NX CAD/CAM, and the TIA Portal engineering framework.'),
            ('Smart Infrastructure', 'Low- and medium-voltage power distribution, electrical switchgear, building automation, and fire safety systems.'),
            ('Mobility & Transport', 'Rail automation, rolling stock, electrification, and intelligent traffic control solutions.'),
        ],
        'products': "SIMATIC PLCs, industrial PCs, SINAMICS frequency converters, and motion control systems; PLM via Teamcenter, NX CAD/CAM, and the TIA Portal engineering framework; Low- and medium-voltage power distribution, electrical switchgear, building automation, and fire safety systems; Rail automation, rolling stock, electrification, and intelligent traffic control solutions."
    },
    'abb': {
        'name': 'ABB', 'img': 'abb.png', 'color': '#CC0000',
        'summary': "ABB is a global technology leader in electrification and automation, enabling a more sustainable and resource-efficient future. Key offerings include electrification products, motion technologies, and robotics. You can review their full scope via the ABB Group Official Website.",
        'desc': (
            "ABB is a pioneering technology leader with over 140 years of history, formed by the 1988 merger of "
            "Sweden's ASEA and Switzerland's Brown, Boveri & Cie. Operating in over 100 countries with roughly "
            "110,000 employees, the company connects engineering expertise and software to optimize how industries "
            "run—making them cleaner, smarter, and more productive under the banner \"Engineered to Outrun\"."
        ),
        'categories': [
            ('Electrification', 'Low- and medium-voltage products.\nCircuit breakers, switches, and switchgear.\nElectric vehicle (EV) charging infrastructure.\nModular substations and power protection.'),
            ('Motion', 'High-efficiency electric motors and generators.\nIndustrial drives and digital powertrain solutions.\nTraction systems for rail and transport.'),
            ('Automation & Robotics', 'Industrial robots, software, and application packages.\nProgrammable Logic Controllers (PLCs) and control systems.\nMeasurement and analytics instrumentation.'),
        ],
        'products': "Low- and medium-voltage products, circuit breakers, switches and switchgear, EV charging infrastructure, modular substations and power protection; high-efficiency electric motors and generators, industrial drives and digital powertrain solutions, traction systems for rail and transport; industrial robots, software and application packages, PLCs and control systems, measurement and analytics instrumentation."
    },
    'cs-electric': {
        'name': 'C&S Electric', 'img': 'cs-electric.png', 'color': '#003399',
        'summary': "C&S Electric Limited is a leading Indian manufacturer and global exporter of electrical equipment, specializing in power control, protection, and distribution products. Core offerings include low-voltage switchgear, final distribution products, and power busbars.",
        'desc': (
            "Founded in 1966, C&S Electric is a trusted name in power management and electrical solutions, serving "
            "power generation, transmission, industrial, and residential sectors worldwide. Known for strict "
            "quality control and continuous innovation, the brand operates state-of-the-art manufacturing "
            "facilities and accredited R&D labs across India."
        ),
        'categories': [
            ('Low Voltage Switchgear', 'Air Circuit Breakers (ACBs) and Moulded Case Circuit Breakers (MCCBs).\nRobusta power contactors, overload relays, and motor starters.\nIndustrial safety, bypass, and changeover switches.'),
            ('Final Power Distribution', 'Miniature Circuit Breakers (MCBs) and Residual Current Circuit Breakers (RCCBs).\nDistribution Boards (DBs).\nElusio and Divino modular switches.'),
            ('Busbars & Bustrunking', 'Metabar LV bustrunking and sandwich/compact air busbars.\nLV and MV isolated/non-segregated phase busducts.'),
            ('Protection & Measurement Devices', 'Numerical relays and advanced transformer protection IEDs.\nMeters, APFC units, and generator controllers.'),
        ],
        'products': "ACBs and MCCBs, Robusta power contactors, overload relays and motor starters, industrial safety/bypass/changeover switches; MCBs and RCCBs, distribution boards, Elusio and Divino modular switches; Metabar LV bustrunking and sandwich/compact air busbars, LV and MV busducts; numerical relays and advanced transformer protection IEDs, meters, APFC units and generator controllers."
    },
    'lauritz-knudsen': {
        'name': 'Lauritz Knudsen', 'img': 'lauritz-knudsen.png', 'color': '#003366',
        'summary': "Lauritz Knudsen Electrical & Automation (formerly L&T Switchgear) is a pioneering force in the electrical and automation industry, carrying forward a rich legacy of over 70 years in India. As a part of the Schneider Electric Group, the brand combines global expertise with deep-rooted local knowledge to power India's growth.",
        'desc': (
            "Renowned for its commitment to the \"Make in India\" initiative and the vision of Viksit Bharat, "
            "Lauritz Knudsen offers world-class solutions in Low Voltage (LV) and Medium Voltage (MV) switchgear, "
            "energy management, and industrial automation. With a robust footprint of over 2 million sq. ft. of "
            "manufacturing capacity and a presence in 500+ cities, the brand is dedicated to delivering safety, "
            "reliability, and innovation across homes, agriculture, infrastructure, and industries.\n\n"
            "Lauritz Knudsen provides a comprehensive range of electrical solutions designed for precision, "
            "durability, and efficiency."
        ),
        'categories': [
            ('Low & Medium Voltage Switchgear', 'Circuit Breakers: Air Circuit Breakers (ACBs) (e.g., Omega series) and Molded Case Circuit Breakers (MCCBs) (e.g., Dsine series) for robust circuit protection.\nSwitch Disconnector Fuses (SDF): Reliable isolation and switching solutions for industrial safety.\nVacuum Circuit Breakers (VCB): Medium-voltage breakers designed for high-performance protection.'),
            ('Power & Final Distribution', 'Distribution Boards: Modular and scalable boards for efficient power distribution in commercial and residential buildings.\nProtection Devices: Miniature Circuit Breakers (MCB), Residual Current Circuit Breakers (RCCB), and RCBOs to ensure safety against overloads and earth leakage.\nBusbar Trunking Systems: S-Line busbars (Class-F insulation) for reliable power transmission in large infrastructures.'),
            ('Motor Control & Automation', 'Contactors & Relays: A wide array of contactors (250–6300 A) and thermal overload relays for precise motor management.\nStarters: Direct-on-Line (DOL) and Star-Delta starters for industrial and agricultural motor control.\nIndustrial Automation: Programmable Logic Controllers (PLCs), HMIs, and variable frequency drives (VFDs) for process optimization.'),
            ('Home Electricals (Wiring Accessories)', 'Modular Switches & Sockets: Premium design series tailored for modern interiors, including:\nenGem: Durable switches with LED indicators and flat designs.\nenglaze: Glass, wood, and metal finish plates for luxury aesthetics.\nentice: Fire-retardant switches with multimedia connectors (HDMI, USB).'),
            ('Agriculture Solutions', 'Pump Controllers: Specialized starters (e.g., MK1DOL) and submersible pump controllers designed to withstand rural power fluctuations and harsh conditions.\nAuto-Source Changeover: Solutions like ACCL (Automatic Changeover with Current Limiter) for seamless generator-to-mains switching.'),
            ('New Energy & Smart Solutions', 'EV Charging Ecosystem: Integrated charging solutions for the growing electric vehicle market.\nSmart Metering: Digital tariff meters and energy management systems for precise monitoring.'),
        ],
        'products': "Omega ACBs and Dsine MCCBs, switch disconnector fuses (SDF), vacuum circuit breakers (VCB); distribution boards, MCB/RCCB/RCBO protection devices, S-Line busbar trunking systems; contactors (250–6300 A) and thermal overload relays, DOL and Star-Delta starters, PLCs/HMIs/VFDs; enGem, englaze and entice modular switches & sockets; MK1DOL pump controllers and ACCL auto-source changeover; EV charging ecosystem and smart metering."
    },
    'eaton': {
        'name': 'Eaton', 'img': 'eaton.png', 'color': '#D71A21',
        'summary': "Eaton is an intelligent power management company founded in 1911 that provides energy-efficient solutions for managing electrical, hydraulic, and mechanical power safely and sustainably across more than 160 countries. Its core product categories include circuit breakers, uninterruptible power supplies (UPS), and variable frequency drives.",
        'desc': (
            "Eaton is dedicated to improving the quality of life and protecting the environment through sustainable "
            "power management technologies. By capitalizing on global trends like electrification and "
            "digitalization, Eaton helps customers across data center, utility, industrial, commercial, and "
            "residential markets solve critical power challenges."
        ),
        'categories': [
            ('Electrical Circuit Protection', 'Miniature and molded case circuit breakers.\nFuses and fuse holders.\nSurge protection devices.'),
            ('Backup Power & Thermal Management', 'Uninterruptible power supplies (UPS).\nPower distribution units (PDUs).\nLiquid and air cooling systems.'),
            ('Industrial Controls & Automation', 'Variable frequency drives (VFDs).\nProgrammable logic controllers (PLCs) and HMIs.\nContactors and motor starters.'),
            ('Power Distribution', 'Switchgear and switchboards.\nPanelboards and loadcenters.\nTransformers.'),
        ],
        'products': "Miniature and molded case circuit breakers, fuses and fuse holders, surge protection devices; UPS, power distribution units (PDUs), liquid and air cooling systems; variable frequency drives (VFDs), PLCs and HMIs, contactors and motor starters; switchgear and switchboards, panelboards and loadcenters, transformers."
    },
    'havells': {
        'name': 'Havells', 'img': 'havells.png', 'color': '#CC0000',
        'summary': "Havells India Limited is a leading Fast-Moving Electrical Goods (FMEG) company and power distribution equipment manufacturer. The brand offers core product lines including fans, lighting, cables, and home appliances.",
        'desc': (
            "Havells is a prominent Indian multinational electrical equipment company with a strong global "
            "footprint spanning over 60 countries. Known for its commitment to quality and \"Make in India\" "
            "manufacturing, Havells produces most of its offerings in-house across multiple state-of-the-art "
            "plants. It caters to residential, commercial, and industrial markets."
        ),
        'categories': [
            ('Fans', 'Ceiling, pedestal, wall, and exhaust fans designed for energy efficiency and style.'),
            ('Lighting', 'Consumer and professional LED lighting, battens, and decorative fixtures.'),
            ('Cables & Wires', 'Safe, fire-resistant flexible cables and power cords.'),
            ('Switchgear', 'Domestic and industrial circuit protection devices, MCBs, and distribution boards.'),
            ('Home & Kitchen Appliances', 'Irons, mixer grinders, air fryers, induction cooktops, and electric kettles.'),
            ('Water Heaters & Purifiers', 'High-efficiency geysers and RO+UV water purification systems.'),
            ('Personal Grooming', 'Hair straighteners, trimmers, and grooming kits.'),
        ],
        'products': "Ceiling, pedestal, wall, and exhaust fans; consumer and professional LED lighting, battens and decorative fixtures; fire-resistant flexible cables and power cords; domestic and industrial MCBs and distribution boards; irons, mixer grinders, air fryers, induction cooktops and electric kettles; geysers and RO+UV water purifiers; hair straighteners, trimmers and grooming kits."
    },
    'anchor': {
        'name': 'Anchor by Panasonic', 'img': 'anchor.png', 'color': '#0033AA',
        'summary': "Panasonic Life Solutions India (formerly known as Anchor Electricals) combines 50 years of trusted Indian heritage with Japanese technological excellence. As a wholly-owned subsidiary of Panasonic Holdings Corporation, the brand is a market leader in electrical construction materials. It is universally recognized for delivering unmatched safety, reliability, and innovative design to Indian households and commercial spaces.",
        'desc': (
            "Panasonic Life Solutions India (formerly known as Anchor Electricals) combines 50 years of trusted "
            "Indian heritage with Japanese technological excellence. As a wholly-owned subsidiary of Panasonic "
            "Holdings Corporation, the brand is a market leader in electrical construction materials. It is "
            "universally recognized for delivering unmatched safety, reliability, and innovative design to Indian "
            "households and commercial spaces."
        ),
        'categories': [
            ('Wiring Devices and Switches', 'Modular Switches: Premium, sleek designs including the Roma, Penta Modular, and Vision series.\nNon-Modular Switches: Traditional, durable, and cost-effective piano switches for everyday use.\nGrid and Plates: Modern, flame-retardant outer plates available in various textures and colors.'),
            ('Wires and Cables', 'Residential Wires: Fire-retardant (FR) and Low Smoke Fumeless (FR-LSH) copper wires for maximum home safety.\nSpecialty Cables: High-grade coaxial TV cables, telephone cables, and LAN cables for seamless connectivity.'),
            ('Switchgears and Power Protection', 'Miniature Circuit Breakers (MCBs): Advanced tripping mechanisms to protect appliances from short circuits and overloads.\nResidual Current Circuit Breakers (RCCBs): High-sensitivity shock protection devices for human safety.\nDistribution Boards (DBs): Ergonomic and aesthetically pleasing enclosures for organized power distribution.'),
            ('LED Lighting Solutions', 'Indoor Lighting: Energy-efficient LED bulbs, battens, downlights, and panel lights for homes and offices.\nOutdoor & Industrial: Heavy-duty floodlights, street lights, and high-bay lighting for commercial spaces.'),
            ('Indoor Air Quality (IAQ) & Fan', 'Ceiling Fans: High-speed, energy-saving fans featuring modern designs and anti-dust technology.\nExhaust Fans: Powerful ventilation solutions for kitchens, bathrooms, and commercial cabins.'),
            ('Home Automation & Smart Solutions', 'Smart Switches: Wi-Fi-enabled touch switches compatible with voice assistants like Alexa and Google Assistant.\nSensors: Motion and occupancy sensors optimized for energy conservation.'),
        ],
        'products': "Roma, Penta Modular and Vision modular switches, piano non-modular switches, flame-retardant grid and plates; FR and FR-LSH residential wires, coaxial TV/telephone/LAN cables; MCBs, RCCBs, and distribution boards; indoor LED bulbs, battens, downlights and panel lights, outdoor floodlights, street lights and high-bay lighting; anti-dust ceiling fans and exhaust fans; Wi-Fi-enabled smart switches and motion/occupancy sensors."
    },
    'kei': {
        'name': 'KEI Wires & Cables', 'img': 'kei.png', 'color': '#003366',
        'summary': "Founded in 1968, KEI Industries Limited is a leading global manufacturer of wires and cables, offering high-tension and low-tension power cables, house wires, and stainless-steel wires to clients in over 60 countries.",
        'desc': (
            "KEI Industries Limited has grown from a modest partnership firm into an Indian multinational "
            "electrical and cabling powerhouse. Headquartered in New Delhi, KEI operates state-of-the-art "
            "manufacturing plants backed by advanced technology. Known for uncompromising safety and adherence to "
            "international quality benchmarks, the brand serves major institutional, industrial, and retail "
            "markets worldwide."
        ),
        'categories': [
            ('Extra-High Voltage (EHV) & High Voltage (HV) Cables', 'Advanced power transmission cables manufactured up to 400 kV.'),
            ('Low Voltage (LV) & Medium Voltage (MV) Cables', 'Robust power and distribution cables designed with PVC, XLPE, and EPR insulation.'),
            ('House Wires & Building Wires', 'Safe, high-performance domestic wiring solutions including flame-retardant (FR) and zero-halogen (HFFR/Banfire) options.'),
            ('Control & Instrumentation Cables', 'Specialized industrial cables providing high thermal stability and protection against electrical interference.'),
            ('Specialty & Flexible Cables', 'Multicore flexible cables, rubber/elastomeric cables, solar cables, fire survival wires, and EV charging cables.'),
        ],
        'products': "EHV and HV power transmission cables up to 400kV; LV and MV power/distribution cables with PVC, XLPE and EPR insulation; house and building wires (FR and HFFR/Banfire); control and instrumentation cables; multicore flexible cables, rubber/elastomeric cables, solar cables, fire survival wires and EV charging cables."
    },
    'polycab': {
        'name': 'Polycab', 'img': 'polycab.png', 'color': '#009933',
        'summary': "Polycab India Limited is India's top electrical brand, offering high-quality wires and cables, electric fans, and LED lighting solutions.",
        'desc': (
            "Polycab is a market leader and India's largest manufacturer of wires and cables. Over the years, the "
            "brand has expanded its footprint into Fast-Moving Electrical Goods (FMEG). Guided by safety, "
            "innovation, and green technology, Polycab serves customers in more than 70 countries with advanced "
            "manufacturing facilities."
        ),
        'categories': [
            ('Wires and Cables', 'House wires (e.g., Green Wire+, Suprema, LF FR).\nLow voltage, medium voltage, and extra-high voltage power cables.\nSpecial-purpose, control, and instrumentation cables.\nCommunication, LAN, and optical fiber cables.'),
            ('Fast-Moving Electrical Goods (FMEG) & Appliances', 'Electric Fans: Ceiling, table, wall, pedestal, and exhaust fans.\nLighting & Luminaires: LED bulbs, panel lights, downlights, and battens.\nSwitches & Switchgear: Modular switches (Levana, Etira), MCBs, RCCBs, and distribution boards.\nOther Essentials: Water heaters, solar products, and conduit pipes.'),
        ],
        'products': "Green Wire+, Suprema and LF FR house wires; LV, MV and EHV power cables; special-purpose, control and instrumentation cables; communication, LAN and optical fiber cables; ceiling, table, wall, pedestal and exhaust fans; LED bulbs, panel lights, downlights and battens; Levana and Etira modular switches, MCBs, RCCBs and distribution boards; water heaters, solar products and conduit pipes."
    },
    'ultra-cab-mfg': {
        'name': 'Ultra Cab', 'img': 'ultra-cab-mfg.png', 'color': '#2c3e50',
        'summary': "Ultracab (India) Limited is a premier manufacturer and exporter of electric wires and cables with over two decades of industry experience, operating from an advanced manufacturing plant in Rajkot, Gujarat. The company offers core products including house wires, submersible flat cables, and industrial flexible cables.",
        'desc': (
            "Experience: Over 22 years of market presence and global exporting.\n"
            "Manufacturing: State-of-the-art facility in Shapar, Rajkot (Gujarat) using modern technology and "
            "strict quality standards.\n"
            "Credentials: Approved vendor for over 100 government entities and major corporate clients."
        ),
        'categories': [
            ('House & Building Wires', 'FR, FRLS, and HRLF variants designed for safe residential and commercial electrification.'),
            ('Submersible Flat Cables', 'Durable 3-core flat cables engineered for deep-well submersible pumps and harsh watery conditions.'),
            ('Industrial Flexible Cables', 'Single and multi-core flexible wires built for high-performance industrial equipment.'),
            ('Power & Control Cables', 'PVC and XLPE insulated low-tension (LT) copper and aluminium armoured/unarmoured cables.'),
            ('Specialty & International Range', 'Solar cables, elevator trailing cables, welding/battery cables, and auto cables.'),
        ],
        'products': "FR, FRLS and HRLF house and building wires; 3-core submersible flat cables; single and multi-core industrial flexible cables; PVC and XLPE insulated LT copper and aluminium armoured/unarmoured power and control cables; solar cables, elevator trailing cables, welding/battery cables and auto cables."
    },
    'norisys': {
        'name': 'Norisys Switches', 'img': 'norisys.png', 'color': '#c0392b',
        'summary': "Norisys is a premier Indian manufacturer founded in 1987, specializing in high-end electrical switchgear, modular switches, and home automation accessories engineered with advanced technology and sophisticated design.",
        'desc': (
            "Established: 1987 in India, with over 30 years of manufacturing excellence.\n"
            "Core Philosophy: Combines high-grade engineering plastics and robust metals to deliver fire-retardant, "
            "highly durable, and aesthetically refined electrical solutions.\n"
            "Application: Ideal for luxury residences, commercial offices, modern hospitals, and premium hotels."
        ),
        'categories': [
            ('Modular Switches & Sockets', 'Sleek, screwless, and snap-fit rocker/touch designs available across popular lines like the CUBE Series, SQUARE Series, and TG9 Series.'),
            ('Fan Regulators & Dimmers', 'Ergonomic, durable rotary and bar-shaped electronic control modules.'),
            ('Hospitality Solutions', 'Specialized guest-room fittings including key card switches, shaver sockets, do-not-disturb indicators, and call-bell systems.'),
            ('Distribution & Protection', 'Compact modular MCBs (Miniature Circuit Breakers) and single-phase motor starters.'),
            ('Accessories & Plates', 'High-speed communication data/telephone sockets, step-marker night lights, optical/acoustic signaling units, and interchangeable designer cover plates.'),
        ],
        'products': "CUBE Series, SQUARE Series and TG9 Series modular switches and sockets; rotary and bar-shaped fan regulators and dimmers; key card switches, shaver sockets, do-not-disturb indicators and call-bell systems; modular MCBs and single-phase motor starters; data/telephone sockets, step-marker night lights, signaling units and designer cover plates."
    },
    'abc-transformers': {
        'name': 'ABC Transformers', 'img': 'abc-transformers.png', 'color': '#e67e22',
        'summary': "ABC Transformers is a trusted Indian manufacturer established in 1993, specializing in high-efficiency power and distribution solutions. Their core product offerings feature Power transformers, Distribution transformers, and Servo voltage stabilizers.",
        'desc': (
            "Founded in 1993 in Noida, Uttar Pradesh, ABC Transformers Pvt. Ltd. is a leading manufacturer and "
            "exporter of power and distribution equipment. With over 30 years of engineering expertise, the "
            "ISO-certified brand builds high-performance electrical units up to 50MVA and 132kV class. They serve "
            "major domestic utilities and global clients across more than 20 countries, emphasizing energy "
            "efficiency and strict adherence to international standards like IS and IEC."
        ),
        'categories': [
            ('Power & Distribution Transformers', 'High-capacity copper-wound oil-cooled (ONAN) units designed for heavy industrial and utility grids.'),
            ('Special Purpose Transformers', 'Includes solar inverter transformers, furnace transformers, and amorphous core energy-saving units.'),
            ('Dry Type & VPI Transformers', 'Safe, low-maintenance, air-cooled options ideal for sensitive indoor commercial settings.'),
            ('Servo Voltage Stabilizers & AVRs', 'Air-cooled and high-tension automatic voltage regulators protecting heavy equipment from voltage fluctuations.'),
            ('Instrument & Isolation Transformers', 'Specialized auto-transformers and ultra-isolation units for clean, noise-free power delivery.'),
            ('HT Switchgear', 'Reliable vacuum circuit breakers (VCB) and breaker panels for high-tension network protection.'),
        ],
        'products': "Copper-wound oil-cooled (ONAN) power and distribution transformers; solar inverter, furnace and amorphous core energy-saving transformers; dry type and VPI transformers; servo voltage stabilizers and AVRs; instrument, isolation and auto-transformers; HT switchgear (vacuum circuit breakers and breaker panels)."
    },
    'sahara-transformers': {
        'name': 'Sahara Transformers', 'img': 'sahara-transformers.png', 'color': '#16a085',
        'summary': "Sahara Transformers is an established manufacturer of high-quality industrial transformers, reactors, and power control units based in Pune, Maharashtra, India. Founded in 2011, the brand delivers reliable energy and custom engineering solutions featuring core products like single-phase and three-phase transformers, distribution transformers, and control panels.",
        'desc': (
            "Established: 2011 in Pune, Maharashtra by Mr. Sudhir Yadav.\n"
            "Expertise: Custom design and manufacturing of electrical power equipment, adhering to stringent "
            "national and international standards.\n"
            "Capabilities: Equipped with automated coil winding machines, vacuum impregnation plants, and advanced "
            "in-house testing facilities."
        ),
        'categories': [
            ('Transformers', 'Single-phase, three-phase, step-down, isolation, auto, and distribution transformers up to 2000 KVA.'),
            ('Reactors & Instrument Units', 'LT/HT reactors, harmonic reactors, and HT potential/current transformers.'),
            ('Industrial Equipment', 'Control and APFC panels, plating rectifiers, UPS, battery chargers, and welding machines.'),
        ],
        'products': "Single-phase, three-phase, step-down, isolation, auto and distribution transformers up to 2000 KVA; LT/HT reactors, harmonic reactors and HT potential/current transformers; control and APFC panels, plating rectifiers, UPS, battery chargers and welding machines."
    },
    'raychem': {
        'name': 'Raychem (TE Connectivity)', 'img': 'raychem.png', 'color': '#FF6600',
        'summary': "Raychem is a globally recognized engineering brand (managed via TE Connectivity and regional partners like Raychem RPG) renowned for pioneering heat-shrink technology, high-performance insulation, and reliable electrical connection systems designed for harsh industrial, aerospace, and power infrastructure environments.",
        'desc': (
            "Pioneering Innovation: Invented revolutionary cross-linked polymer and self-regulating trace heating "
            "solutions.\n"
            "Global Trust: Trusted across power grids, defense, automotive, and oil & gas sectors for extreme "
            "durability.\n"
            "Harsh Environment Resilience: Engineered to withstand severe weathering, UV light, pollution, and "
            "chemical exposure."
        ),
        'categories': [
            ('Heat Shrink Tubing and Sleeves', 'Industry-standard polyolefin tubing, molded parts, and end caps for insulation and sealing.'),
            ('Cable Accessories', 'Medium and high-voltage cable joints, terminations, and screened connectors up to extra-high voltage applications.'),
            ('Wire and Cable', 'High-performance hook-up wires, specialized cable assemblies, and harnessing components.'),
            ('Electrical Protection', 'Polymeric surge arresters, insulators, and asset/wildlife protection components.'),
            ('Industrial Infrastructure', 'Robust cable management solutions, clamping systems, and specialized distribution components.'),
        ],
        'products': "Polyolefin heat shrink tubing, molded parts and end caps; medium and high-voltage cable joints, terminations and screened connectors; hook-up wires and cable assemblies; polymeric surge arresters, insulators and asset/wildlife protection components; cable management and clamping systems."
    },
    'joint-mask': {
        'name': 'Joint Mask Company', 'img': 'joint-mask.png', 'color': '#2980b9',
        'summary': "Jointmask is a certified company specializing in the development, manufacturing, and marketing of high-quality heat shrink cable jointing kits and accessories up to 66 kV. Their core product offerings include low and high voltage cable joints, heat shrink breakouts, rain skirts/sheds, and resin-cast cable accessories.",
        'desc': (
            "Who we are: A trusted maker and global supplier of reliable power distribution and electrical "
            "insulation solutions.\n"
            "What we do: Design and test long-lasting heat shrink systems that match the full design life cycle of "
            "cables.\n"
            "Where we serve: Supplying industrial and power sectors across domestic and international markets."
        ),
        'categories': [
            ('Heat Shrink Cable Jointing Kits', 'Engineered for low, medium, and high voltage applications up to 66 kV.'),
            ('Heat Shrink HT Breakouts', 'Anti-tracking moisture seals for 3-core cables up to 36 kV.'),
            ('Heat Shrink Rain Skirts / Sheds', 'Creepage extension skirts designed to prevent short circuits during wet weather.'),
            ('Resin-Cast Cable Accessories', 'Clear, UV-resistant, impact-strong polycarbonate joints for straight and branch setups.'),
        ],
        'products': "Heat shrink cable jointing kits for LV, MV and HV applications up to 66 kV; heat shrink HT breakouts for 3-core cables up to 36 kV; heat shrink rain skirts/sheds; resin-cast, UV-resistant polycarbonate cable accessories."
    },
    'remedies-earthing': {
        'name': 'Remedies Earthing Company', 'img': 'remedies-earthing.png', 'color': '#4a7c59',
        'summary': "Remedies Earthing Systems is an ISO 9001:2015 certified manufacturer and supplier established in 2006, specializing in maintenance-free chemical earthing, lightning protection, and surge protection systems. The brand delivers reliable safety solutions for industrial, commercial, and residential applications.",
        'desc': (
            "Founded: 2006 in Lucknow, Uttar Pradesh, India.\n"
            "Focus: High-performance electrical safety, corrosion-resistant grounding, and fault current dissipation.\n"
            "Reach: Trusted national and international supplier serving major markets."
        ),
        'categories': [
            ('Electrodes & Rods', 'Copper bonded rods, GI earthing electrodes, and copper earthing electrodes designed for deep-earth longevity.'),
            ('Lightning Arresters', 'ESE (Early Streamer Emission) active lightning rods and conventional copper arresters.'),
            ('Compounds & Backfill', 'Earthing backfill compounds and conductive earth-enhancing powders (like Eric) to lower soil resistance.'),
            ('Protection & Accessories', 'Surge protection devices, earth pit covers, super earthing kits, and mobile portable earthing kits.'),
        ],
        'products': "Copper bonded rods, GI and copper earthing electrodes; ESE active and conventional copper lightning arresters; earthing backfill compounds and Eric conductive earth-enhancing powders; surge protection devices, earth pit covers, super earthing kits and portable earthing kits."
    },
    'axis': {
        'name': 'Axis Electrical Components', 'img': 'axis.png', 'color': '#CC0000',
        'summary': "Axis (Axis Electrical Components) is a global leader and premier manufacturer of Earthing and Lightning Protection Systems. With over 30 years of expertise, Axis supplies UL-listed and international standard-compliant safety equipment to projects across more than 80 countries.",
        'desc': (
            "Axis is an ISO 9001:2015 certified Indian manufacturer and exporter specializing in non-ferrous and "
            "electrical safety components. Their systems are built to rigid global benchmarks—such as IEC, BS, and "
            "UL—serving critical power, industrial, telecom, and utility sectors worldwide."
        ),
        'categories': [
            ('Earth Rods & Electrodes', 'Corrosion-resistant copper-bonded, solid copper, and stainless steel rods designed for deep-driving and high fault-current capacity.'),
            ('Earth Enhancing Compounds', 'Conductive backfilling materials like Axifill, engineered to permanently lower soil resistivity and stabilize ground performance.'),
            ('Earthing Plates & Strips', 'High-surface-area copper, GI, and aluminum plates and strips used for reliable ground termination.'),
            ('Clamps, Lugs & Connectors', 'Heavy-duty brass, copper, and bimetallic clamps, couplers, and structural bonds.'),
            ('Exothermic Welding Systems', 'AXIWELD powder and molds for permanent, molecular-level copper-to-copper or copper-to-steel connections.'),
            ('Lightning Protection Systems', 'Air terminals, ESE lightning arresters, and down-conductor components.'),
        ],
        'products': "Copper-bonded, solid copper and stainless steel earth rods and electrodes; Axifill earth enhancing compounds; copper, GI and aluminum earthing plates and strips; brass, copper and bimetallic clamps, lugs and connectors; AXIWELD exothermic welding systems; lightning air terminals, ESE arresters and down-conductor components."
    },
    'philips': {
        'name': 'Philips Lighting', 'img': 'philips.png', 'color': '#0077CC',
        'summary': "Philips Lighting (Signify) is the global leader in lighting solutions, pioneering high-quality, energy-efficient illumination for over 130 years. The brand blends innovation with sustainability to transform homes, businesses, and urban spaces. Known for its world-class engineering, Philips focuses on improving lives through meaningful, smart, and durable lighting technology.",
        'desc': (
            "Philips Lighting (Signify) is the global leader in lighting solutions, pioneering high-quality, "
            "energy-efficient illumination for over 130 years. The brand blends innovation with sustainability to "
            "transform homes, businesses, and urban spaces. Known for its world-class engineering, Philips focuses "
            "on improving lives through meaningful, smart, and durable lighting technology."
        ),
        'categories': [
            ('Smart Lighting (Philips Hue)', 'Advanced connected bulbs, lightstrips, and lamps that feature millions of colors, automated schedules, and smart home synchronization.'),
            ('LED Bulbs & Tubes', 'Highly energy-efficient, long-lasting bulbs available in various bases, shapes, and warm-to-cool color temperatures to replace traditional lighting.'),
            ('Indoor Luminaires', 'Stylish ceiling lights, downlights, spotlights, and pendant lamps designed to complement modern residential and commercial interiors.'),
            ('Outdoor Lighting', 'Weather-resistant floodlights, wall lanterns, solar-powered garden lights, and path illuminators engineered for security and aesthetics.'),
            ('Professional & Industrial Lighting', 'High-performance high-bays, street lighting, and office linear fixtures optimized for maximum productivity and energy savings.'),
        ],
        'products': "Philips Hue connected bulbs, lightstrips and lamps; energy-efficient LED bulbs and tubes; ceiling lights, downlights, spotlights and pendant lamps; weather-resistant floodlights, wall lanterns and solar garden lights; high-bays, street lighting and office linear fixtures."
    },
    'wipro': {
        'name': 'Wipro Lighting', 'img': 'wipro.png', 'color': '#00539f',
        'summary': "Wipro Lighting is a pioneer in manufacturing state-of-the-art LED lighting solutions. We blend deep design aesthetics with cutting-edge technology to create smart, energy-efficient, and sustainable illumination for diverse spaces. Guided by our core philosophy of innovation and sustainability, we deliver human-centric lighting solutions that enhance productivity, foster well-being, and transform modern workspaces and urban environments.",
        'desc': (
            "Wipro Lighting is a pioneer in manufacturing state-of-the-art LED lighting solutions. We blend deep "
            "design aesthetics with cutting-edge technology to create smart, energy-efficient, and sustainable "
            "illumination for diverse spaces. Guided by our core philosophy of innovation and sustainability, we "
            "deliver human-centric lighting solutions that enhance productivity, foster well-being, and transform "
            "modern workspaces and urban environments."
        ),
        'categories': [
            ('Commercial Office Lighting', 'Recessed Luminaires: Sleek, glare-free ceiling panels optimized for modern workspaces.\nSuspended Lights: Linear profiles that combine functional task lighting with architectural design.\nDownlights: Energy-efficient spotlights for ambient corridor and cabin illumination.'),
            ('Industrial & Warehousing Solutions', 'High-Bay & Low-Bay LED Lights: High-lumen fixtures built for factories, warehouses, and heavy engineering plants.\nCleanroom Luminaires: Specialized, dust-proof, and vapor-proof lighting for pharma and healthcare facilities.\nFlameproof Lighting: Certified, heavy-duty lighting designed for hazardous and volatile environments.'),
            ('Smart & Connected Lighting (IoT)', 'Power over Ethernet (PoE) Lighting: Smart fixtures that share data and power via a single network cable.\nWireless Control Systems: Advanced dimming, scheduling, and motion-sensing systems for maximum energy savings.\nHuman-Centric Lighting (HCL): Systems that mimic natural daylight cycles to improve mood and alertness.'),
            ('Outdoor & Urban Lighting', 'Smart Street Lights: IoT-enabled, dimmable street lighting networks for safer, smarter cities.\nLandscape & Facade Illumination: Floodlights and bollards engineered to enhance architectural exteriors.\nHigh-Mast Lighting: Power-packed high masts for large open areas, ports, and transport hubs.'),
            ('Healthcare & Retail Lighting', 'Anti-Microbial Lighting: Specialized fixtures designed to curb bacterial growth in sterile clinical spaces.\nAccent & Track Lights: High color-rendering (CRI) display lighting to make retail merchandise pop.'),
        ],
        'products': "Recessed luminaires, suspended lights and downlights for offices; high-bay/low-bay, cleanroom and flameproof lighting for industrial use; PoE lighting, wireless control systems and human-centric lighting (HCL); smart street lights, landscape/facade illumination and high-mast lighting; anti-microbial lighting and accent/track lights for healthcare and retail."
    },
    'upshine': {
        'name': 'Upshine Lighting', 'img': 'upshine.png', 'color': '#f39c12',
        'summary': "Upshine Lighting is a leading global LED manufacturer specializing in innovative commercial, architectural, and residential lighting solutions. Core product lines include recessed downlights, LED track lights, and smart IoT lighting.",
        'desc': (
            "Established in 2009 and headquartered in Shenzhen, China, Upshine Lighting is a client-focused, "
            "technology-driven LED manufacturer and differentiated solutions provider. With over 95% of products "
            "featuring self-designed original concepts, the brand emphasizes robust research and development, "
            "strict quality testing, and versatile OEM/ODM services for worldwide markets."
        ),
        'categories': [
            ('Professional Commercial Lighting', 'High-efficiency recessed downlights.\nModular track lights.\nSurface-mounted and suspended panel lights.'),
            ('Architectural & Acoustic Lighting', 'Precision-optics architectural luminaires.\nHarmony Glow acoustic lighting integrating PET sound-absorbing materials.\nDecorative up-and-down wall washers.'),
            ('Smart Lighting & Drivers', 'Casambi IoT, Bluetooth, Zigbee, and Wi-Fi smart controls.\nAdvanced driver solutions including DALI/DALI-2 and 0-10V dimming.'),
        ],
        'products': "High-efficiency recessed downlights, modular track lights, surface-mounted and suspended panel lights; precision-optics architectural luminaires, Harmony Glow acoustic lighting, decorative wall washers; Casambi IoT, Bluetooth, Zigbee and Wi-Fi smart controls, DALI/DALI-2 and 0-10V dimming drivers."
    },
    'enrich': {
        'name': 'Enrich Lighting', 'img': 'enrich.png', 'color': '#27ae60',
        'summary': "Enrich Lighting is a high-tech manufacturer specializing in advanced commercial, architectural, and industrial LED lighting solutions. Founded with a strong commitment to R&D and eco-friendly innovation, the brand offers cutting-edge products like LED Linear Lights, Architectural Pendant Fixtures, and Industrial High Bay Lights.",
        'desc': (
            "Shenzhen Enrich Lighting Co., Ltd. is a professional high-tech enterprise dedicated to the research, "
            "development, manufacturing, and technical service of LED semiconductor illumination. Operating "
            "advanced production facilities under strict ISO9001 and international quality standards, Enrich "
            "Lighting delivers energy-efficient, long-lasting, and visually striking lighting solutions for global "
            "commercial, office, and industrial spaces."
        ),
        'categories': [
            ('LED Linear & Profile Lights', 'Sleek extruded aluminum designs customized in straight, curved, ring, and geometric shapes for modern architectural aesthetics.'),
            ('Acoustic LED Lighting', 'Sound-absorbing functional fixtures combining noise reduction with uniform illumination for open-plan offices.'),
            ('Pendant & Decorative Chandeliers', 'Contemporary statement fixtures featuring tunable CCT, dimming capabilities, and smart controls.'),
            ('Commercial & Recessed Downlights', 'High-efficiency directional and general illumination fixtures for retail and corporate interiors.'),
            ('Industrial & Outdoor Luminaires', 'Robust LED High Bay Lights and waterproof IP65/IP66 linear systems designed for demanding work environments.'),
        ],
        'products': "Extruded aluminum LED linear and profile lights in straight, curved, ring and geometric shapes; acoustic LED lighting; pendant and decorative chandeliers with tunable CCT and smart controls; commercial and recessed downlights; LED high bay lights and waterproof IP65/IP66 linear systems."
    },
    'euleep': {
        'name': 'Euleep Lighting', 'img': 'euleep.png', 'color': '#e74c3c',
        'summary': "Euleep Lighting is a specialized LED lighting manufacturer focused on custom oversized, curved, and linear fixtures as well as functional commercial and residential solutions. They deliver energy-efficient, high-quality designs with comprehensive project support.",
        'desc': (
            "Specialty: Large-scale custom curved shapes, rings, and linear architectural systems.\n"
            "Services: End-to-end support including custom design, layout planning, and project budgeting.\n"
            "Markets: Global commercial, retail, fitness, and residential applications."
        ),
        'categories': [
            ('Ring & Circle Lights', 'Circular fixtures, ring pendant lights, and solid circle chandeliers.'),
            ('Linear LED Systems', 'Seamless linkable aluminum profile and pendant lights for modern workspaces and studios.'),
            ('Commercial & Utility Fixtures', 'LED downlights, cabinet lights, motion sensor lights, and high-bay industrial lights.'),
        ],
        'products': "Circular fixtures, ring pendant lights and solid circle chandeliers; linkable aluminum profile and pendant linear LED systems; LED downlights, cabinet lights, motion sensor lights and high-bay industrial lights."
    },
    'passun': {
        'name': 'Passun Lighting', 'img': 'passun.png', 'color': '#8e44ad',
        'summary': "Passun Lighting is a premier manufacturer and supplier of advanced LED and aluminum architectural, residential, and outdoor lighting fixtures. The brand offers core product ranges including architectural spotlights, magnetic track lights, outdoor garden and wall lights, and indoor linear profiles.",
        'desc': (
            "Passun Lighting is an established global leader in innovative lighting design and manufacturing, with "
            "roots tracing back over two decades. Known for blending performance with modern aesthetics, the "
            "company specializes in producing durable high-power LED systems and precision-engineered aluminum "
            "fixtures. Serving global residential, commercial, and architectural markets, Passun emphasizes "
            "factory-direct value, robust R&D, and versatile OEM/ODM capabilities."
        ),
        'categories': [
            ('Architectural & Commercial Lighting', 'Surface/recessed downlights, adjustable surface spotlights, and flexible 48V magnetic track systems designed for modern retail, hospitality, and office spaces.'),
            ('Outdoor & Landscape Lighting', 'Weather-resistant IP65 wall sconces, lawn bollards, and garden path lights engineered from high-grade aluminum with warm color temperatures (3000K) and long-term warranties.'),
            ('Residential & Interior Fixtures', 'Stylish pendant profiles, decorative wall fixtures, and modern chandeliers tailored for contemporary homes.'),
            ('Components & Basics', 'LED panels, lamp casings, strip lights, and specialized housings (GU10, AR111) built for professional installation flexibility.'),
        ],
        'products': "Surface/recessed downlights, adjustable spotlights and 48V magnetic track systems; IP65 wall sconces, lawn bollards and garden path lights; pendant profiles, decorative wall fixtures and chandeliers; LED panels, lamp casings, strip lights and GU10/AR111 housings."
    },
    'bravo-cable-trays': {
        'name': 'Bravo Cable Trays', 'img': 'bravo-cable-trays.png', 'color': '#7f8c8d',
        'summary': "Bravo Cable Trays is a trusted ISO 9001:2015 certified manufacturer and supplier specializing in high-quality cable management solutions, offering core products like ladder cable trays, perforated cable trays, and industrial cable ducts. Their systems provide safe, durable support for electrical and data networks across industrial and commercial spaces.",
        'desc': (
            "Trusted Leader: Recognized for reliability, high performance, and innovation in cable support "
            "systems.\n"
            "Quality Standards: Operates as an ISO 9001:2015 certified enterprise ensuring sturdy manufacturing.\n"
            "Wide Application: Serves electrical, construction, automotive, power distribution, and data center "
            "sectors."
        ),
        'categories': [
            ('Ladder Type Cable Trays', 'Built for heavy-duty power cables and massive infrastructure work.'),
            ('Perforated Type Cable Trays', 'Designed with ventilation holes to prevent heat buildup in cables.'),
            ('Industrial Cable Ducts', 'Secure and enclosed setups for routing complex wiring safely.'),
            ('Wire Mesh Trays', 'Flexible, lightweight open-wire builds for fast data and network routing.'),
            ('FRP Cable Trays', 'Fiber-reinforced plastic options built for harsh, chemical, or corrosive environments.'),
            ('Underfloor Trunking Systems', 'Discreet cable management solutions for commercial floors.'),
        ],
        'products': "Ladder type and perforated type cable trays, industrial cable ducts, wire mesh trays, FRP cable trays for corrosive environments, underfloor trunking systems."
    },
    'asiatic': {
        'name': 'Asiatic Electrical and Switchgear', 'img': 'asiatic.png', 'color': '#2c3e50',
        'summary': "Established in 1972, Asiatic Electrical and Switchgear has over five decades of expertise in designing and manufacturing reliable low-voltage and medium-voltage power distribution systems. Their core medium-voltage offerings include 11–36 kV Vacuum Circuit Breaker (VCB) panels, compact substations, and robust outdoor distribution equipment.",
        'desc': (
            "Founded: 1972 with extensive experience in power distribution.\n"
            "Focus: High-performance engineering for safe, efficient electrical networks.\n"
            "Reach: Trusted supplier for utility, industrial, and commercial power systems."
        ),
        'categories': [
            ('11–36 kV VCB Panels', 'Indoor and outdoor metal-clad vacuum circuit breaker panels designed for dependable circuit protection and fault isolation.'),
            ('Compact Substations (PSS/CSS)', 'Factory-built, skid- or enclosure-mounted transformer substations for space-saving MV distribution.'),
            ('MV Protection & Switching Equipment', '11–33 kV silicon insulators, surge arrestors, drop-out fuse cutouts, and air break switches.'),
            ('Low-Voltage Support Gear', 'Distribution boards, feeder pillars, and heavy-duty LV cutouts.'),
        ],
        'products': "11–36 kV indoor and outdoor metal-clad VCB panels; compact substations (PSS/CSS); 11–33 kV silicon insulators, surge arrestors, drop-out fuse cutouts and air break switches; distribution boards, feeder pillars and heavy-duty LV cutouts."
    },
    'ortea-next': {
        'name': 'Ortea Next', 'img': 'ortea-next.png', 'color': '#1b4f8a',
        'summary': "Founded in Italy in 1969, Ortea Next is a global leader in power quality and energy efficiency solutions. The brand provides robust technological systems—including voltage stabilizers, power factor correction systems, and active harmonic filters—to over 100 countries, ensuring stable, safe, and efficient industrial power networks.",
        'desc': (
            "Founded in Italy in 1969, Ortea Next is a global leader in power quality and energy efficiency "
            "solutions. The brand provides robust technological systems—including voltage stabilizers, power "
            "factor correction systems, and active harmonic filters—to over 100 countries, ensuring stable, safe, "
            "and efficient industrial power networks."
        ),
        'categories': [
            ('Voltage Stabilizers', 'Electro-mechanical and static digital voltage regulators (such as Vega, Orion, and Sirius) designed to protect sensitive equipment from grid fluctuations.'),
            ('Voltage Sag & Micro-Interruption Compensators', 'High-speed systems that eliminate sudden voltage drops and micro-interruptions without requiring batteries.'),
            ('Power Factor Correction Systems', 'Low and medium-voltage automated correction units that lower reactive energy costs and ensure regulatory compliance.'),
            ('Active Harmonic Filters', 'Advanced filter lines that eradicate electrical harmonics to prevent equipment failure and boost grid performance.'),
            ('LV Transformers and Reactors', 'Custom-designed low-voltage isolation units and chokes built to reduce power losses.'),
            ('Smart Energy Efficiency Devices', 'Dynamic voltage optimizers (such as Enersolve and ComEC) created to cut energy consumption and secure a fast return on investment.'),
        ],
        'products': "Vega, Orion and Sirius voltage stabilizers; voltage sag and micro-interruption compensators; low and medium-voltage power factor correction systems; active harmonic filters; LV transformers and reactors; Enersolve and ComEC dynamic voltage optimizers."
    },
    'elettromeccanica-piossasco': {
        'name': 'Elettromeccanica Piossasco', 'img': 'elettromeccanica-piossasco.png', 'color': '#34495e',
        'summary': "Founded in 1962 and operating from Via Giovanni Berchet 24, Piossasco (TO), Italy, Elettromeccanica Piossasco Srl delivers high-precision, customized electromechanical solutions. Combining rigorous European raw material sourcing, ISO quality frameworks, and CEI EN 60076 compliant testing, the company ensures complete operational continuity and environmental compliance (E3-C2-F1 certifications) for civil, industrial, and major infrastructural projects worldwide.",
        'desc': (
            "Founded in 1962 and operating from Via Giovanni Berchet 24, Piossasco (TO), Italy, Elettromeccanica "
            "Piossasco Srl delivers high-precision, customized electromechanical solutions. Combining rigorous "
            "European raw material sourcing, ISO quality frameworks, and CEI EN 60076 compliant testing, the "
            "company ensures complete operational continuity and environmental compliance (E3-C2-F1 "
            "certifications) for civil, industrial, and major infrastructural projects worldwide."
        ),
        'categories': [
            ('Cast Resin Transformers', 'High-performance units ranging from 50 kVA to 4000+ kVA with insulation classes up to 24 kV; ideal for eco-friendly, low-maintenance indoor and industrial deployment.'),
            ('Oil-Immersed Transformers', 'Three-phase distribution units spanning 50 kVA to 6000 kVA (up to 33 kV), equipped with robust porcelain bushings, conservators, and overpressure safety values.'),
            ('Dry-Type Transformers', 'Compact low-to-medium voltage configurations built with pure copper windings for specialized localized power regulation.'),
            ('Custom & Special Transformers', 'Tailor-made engineering variants explicitly designed around unique client voltage requirements, spatial limitations, and harsh tropical or arctic operating environments.'),
            ('After-Sales & Maintenance Services', 'Full lifecycle support featuring 24-hour diagnostic assistance, on-site testing, and specialized repairs.'),
        ],
        'products': "Cast resin transformers (50 kVA to 4000+ kVA, up to 24 kV); oil-immersed three-phase distribution transformers (50 kVA to 6000 kVA, up to 33 kV); dry-type transformers with pure copper windings; custom and special transformers; after-sales and maintenance services."
    },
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