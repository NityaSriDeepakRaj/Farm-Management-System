// Farm Management System Common JS helpers

// API base URL — same origin when served by Flask; fallback for file:// opens
const API_BASE = window.location.protocol === 'file:'
    ? 'http://127.0.0.1:5000'
    : `${window.location.protocol}//${window.location.host}`;

function apiUrl(endpoint) {
    return `${API_BASE}/api/${endpoint.replace(/^\//, '')}`;
}

// Verify backend is reachable before pages load data
async function checkBackend() {
    try {
        const response = await fetch(apiUrl('health'));
        if (!response.ok) throw new Error('Backend unavailable');
    } catch (err) {
        console.error(err);
        showToast('Cannot reach Flask backend. Run: cd backend && python app.py', 'error');
    }
}

// Toast Notifications Helper
function showToast(message, type = 'success') {
    // Check if container exists, create if not
    let container = document.getElementById('toast-container');
    if (!container) {
        container = document.createElement('div');
        container.id = 'toast-container';
        container.className = 'toast-container position-fixed bottom-0 end-0 p-3';
        container.style.zIndex = '1080';
        document.body.appendChild(container);
    }

    const toastId = 'toast-' + Date.now();
    const borderClass = type === 'success' ? 'border-success' : 'border-danger';
    const textClass = type === 'success' ? 'text-success' : 'text-danger';
    const iconClass = type === 'success' ? 'fa-check-circle' : 'fa-exclamation-circle';

    const toastHTML = `
        <div id="${toastId}" class="toast toast-custom border-start border-4 ${borderClass} align-items-center" role="alert" aria-live="assertive" aria-atomic="true" data-bs-delay="4000">
            <div class="d-flex">
                <div class="toast-body d-flex align-items-center">
                    <i class="fas ${iconClass} ${textClass} me-2 fs-5"></i>
                    <div><strong>${message}</strong></div>
                </div>
                <button type="button" class="btn-close me-2 m-auto" data-bs-dismiss="toast" aria-label="Close"></button>
            </div>
        </div>
    `;

    container.insertAdjacentHTML('beforeend', toastHTML);
    const toastElement = document.getElementById(toastId);
    const bsToast = new bootstrap.Toast(toastElement);
    bsToast.show();

    // Remove from DOM when hidden
    toastElement.addEventListener('hidden.bs.toast', () => {
        toastElement.remove();
    });
}

// Delete confirmation modal (Bootstrap popup)
function confirmDelete(options = {}) {
    const {
        title = 'Confirm Delete',
        message = 'Are you sure you want to delete this record? This action cannot be undone.',
        confirmText = 'Delete',
        cancelText = 'Cancel'
    } = options;

    return new Promise((resolve) => {
        let modal = document.getElementById('deleteConfirmModal');

        if (!modal) {
            document.body.insertAdjacentHTML('beforeend', `
                <div class="modal fade" id="deleteConfirmModal" tabindex="-1" aria-labelledby="deleteConfirmModalLabel" aria-hidden="true">
                    <div class="modal-dialog modal-dialog-centered">
                        <div class="modal-content border-0 shadow-lg rounded-4 overflow-hidden">
                            <div class="modal-header border-0 bg-danger bg-opacity-10">
                                <h5 class="modal-title fw-bold text-danger" id="deleteConfirmModalLabel">
                                    <i class="fas fa-exclamation-triangle me-2"></i><span id="deleteConfirmTitle"></span>
                                </h5>
                                <button type="button" class="btn-close" data-bs-dismiss="modal" aria-label="Close"></button>
                            </div>
                            <div class="modal-body py-4">
                                <p class="mb-0 text-secondary" id="deleteConfirmMessage"></p>
                            </div>
                            <div class="modal-footer border-0 bg-light">
                                <button type="button" class="btn btn-outline-secondary rounded-pill px-4" id="deleteConfirmCancel"></button>
                                <button type="button" class="btn btn-danger rounded-pill px-4" id="deleteConfirmOk">
                                    <i class="fas fa-trash-alt me-1"></i><span id="deleteConfirmOkText"></span>
                                </button>
                            </div>
                        </div>
                    </div>
                </div>
            `);
            modal = document.getElementById('deleteConfirmModal');
        }

        document.getElementById('deleteConfirmTitle').textContent = title;
        document.getElementById('deleteConfirmMessage').textContent = message;
        document.getElementById('deleteConfirmCancel').textContent = cancelText;
        document.getElementById('deleteConfirmOkText').textContent = confirmText;

        const bsModal = bootstrap.Modal.getOrCreateInstance(modal);
        const cancelBtn = document.getElementById('deleteConfirmCancel');
        const okBtn = document.getElementById('deleteConfirmOk');

        let settled = false;

        const cleanup = () => {
            okBtn.removeEventListener('click', onConfirm);
            cancelBtn.removeEventListener('click', onCancel);
            modal.removeEventListener('hidden.bs.modal', onHidden);
        };

        const finish = (value) => {
            if (settled) return;
            settled = true;
            cleanup();
            bsModal.hide();
            resolve(value);
        };

        const onConfirm = () => finish(true);
        const onCancel = () => finish(false);
        const onHidden = () => finish(false);

        okBtn.addEventListener('click', onConfirm);
        cancelBtn.addEventListener('click', onCancel);
        modal.addEventListener('hidden.bs.modal', onHidden);

        bsModal.show();
    });
}

// Route Guard Check (simple check for logged in user)
function checkAuth() {
    const isLoggedIn = sessionStorage.getItem('fms_logged_in');
    if (!isLoggedIn && !window.location.href.includes('login.html')) {
        window.location.href = 'login.html';
    }
}

// Run auth check on page load except for login page
if (!window.location.href.includes('login.html')) {
    checkAuth();
    document.addEventListener('DOMContentLoaded', checkBackend);
}

// Function to log out
function logout() {
    sessionStorage.removeItem('fms_logged_in');
    window.location.href = 'login.html';
}
