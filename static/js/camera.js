document.addEventListener('DOMContentLoaded', () => {
    const video = document.getElementById('video');
    const canvas = document.getElementById('canvas');
    const captureBtn = document.getElementById('captureBtn');
    const faceImageInput = document.getElementById('face_image');
    const captureStatus = document.getElementById('captureStatus');
    const submitBtn = document.getElementById('submitBtn'); // For register page
    const verifyForm = document.getElementById('verifyFaceForm'); // For verify page

    if (!video) return;

    // Request camera access
    navigator.mediaDevices.getUserMedia({ video: true })
        .then(stream => {
            video.srcObject = stream;
        })
        .catch(err => {
            console.error("Error accessing camera: ", err);
            alert("Camera access is required for Face Recognition. Please allow access.");
        });

    if (captureBtn) {
        captureBtn.addEventListener('click', () => {
            captureFace();
        });
    }

    if (verifyForm) {
        verifyForm.addEventListener('submit', (e) => {
            e.preventDefault();
            captureFace();
            
            // Show loading state
            const btn = verifyForm.querySelector('button[type="submit"]');
            btn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Verifying...';
            btn.disabled = true;

            const formData = new FormData(verifyForm);
            
            fetch(verifyForm.action, {
                method: 'POST',
                body: formData
            })
            .then(response => response.json())
            .then(data => {
                if (data.success) {
                    window.location.href = data.redirect;
                } else {
                    alert(data.message || 'Face verification failed.');
                    btn.innerHTML = 'Verify Identity <i class="fas fa-fingerprint"></i>';
                    btn.disabled = false;
                }
            })
            .catch(err => {
                console.error(err);
                alert('An error occurred during verification.');
                btn.innerHTML = 'Verify Identity <i class="fas fa-fingerprint"></i>';
                btn.disabled = false;
            });
        });
    }

    function captureFace() {
        // Draw current video frame to canvas
        const context = canvas.getContext('2d');
        canvas.width = video.videoWidth;
        canvas.height = video.videoHeight;
        context.drawImage(video, 0, 0, canvas.width, canvas.height);
        
        // Convert to base64
        const dataUrl = canvas.toDataURL('image/jpeg');
        faceImageInput.value = dataUrl;
        
        if (captureStatus) {
            captureStatus.style.display = 'block';
        }
        
        if (submitBtn) {
            submitBtn.disabled = false;
        }
    }
});
