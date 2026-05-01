// Minimal front-end wiring for the MVP UI
async function uploadImage(event) {
  event.preventDefault();
  const form = document.getElementById('upload-form');
  const formData = new FormData(form);
  const resp = await fetch('/upload', {
    method: 'POST',
    body: formData
  });
  const json = await resp.json();
  if (json.overlay) {
    const img = document.getElementById('overlay-img');
    img.src = 'data:image/png;base64,' + json.overlay;
  }
}

document.addEventListener('DOMContentLoaded', function() {
  const form = document.getElementById('upload-form');
  form.addEventListener('submit', uploadImage);
});
