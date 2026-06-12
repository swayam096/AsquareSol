// ── NAV HAMBURGER ──────────────────────────────────────────────
function toggleMenu() {
  document.getElementById('main-nav').classList.toggle('open');
}

// ── CONTACT FORM → sends to info@asquaresol.com via /api/enquiry ──
document.addEventListener('DOMContentLoaded', function () {
  var form = document.getElementById('contact-form');
  if (!form) return;

  form.addEventListener('submit', function (e) {
    e.preventDefault();

    var name     = document.getElementById('name').value.trim();
    var company  = document.getElementById('company').value.trim();
    var email    = document.getElementById('email').value.trim();
    var phone    = document.getElementById('phone').value.trim();
    var interest = document.getElementById('interest').value;
    var message  = document.getElementById('message').value.trim();

    if (!name || !email || !message) {
      alert('Please fill in all required fields (Name, Email, Message).');
      return;
    }

    var btn = form.querySelector('button[type="submit"]');
    btn.textContent = 'Sending…';
    btn.disabled = true;

    fetch('/api/enquiry', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ name, company, email, phone, interest, message })
    })
    .then(function (r) { return r.json(); })
    .then(function (data) {
      var banner = document.getElementById('form-success');
      banner.textContent = '✅ ' + data.message;
      banner.style.display = 'block';
      form.reset();
      btn.textContent = 'Send Enquiry';
      btn.disabled = false;
      window.scrollTo({ top: banner.offsetTop - 100, behavior: 'smooth' });
    })
    .catch(function () {
      alert('Something went wrong. Please email us directly at info@asquaresol.com');
      btn.textContent = 'Send Enquiry';
      btn.disabled = false;
    });
  });
});
