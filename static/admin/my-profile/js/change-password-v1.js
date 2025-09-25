var emsgs = {
    'current_password': {
        'required': 'Please enter current password',
        'min': 'Minimum 6 characters is required',
        'max': 'Password should not exceed 50 characters'
    },
    'new_password': {
        'required': 'Please enter new password',
        'min': 'Minimum 6 characters is required',
        'max': 'Password should not exceed 50 characters'
    }
};

function validate_current_password() {
    return validate_string_length(document.getElementById('current-password').value, 20, 6);
};

function validate_new_password() {
    return validate_string_length(document.getElementById('new-password').value, 20, 6);
};

function verify_current_password() {
    var err = 'current-password-err';
    var vr = validate_current_password().status;
    if (vr === 'null') {
        set_frm_err(err, emsgs['current_password']['required']);
    }
    else if (vr === 'min-error') {
        set_frm_err(err, emsgs['current_password']['min']);
    }
    else if (vr === 'l-error') {
        set_frm_err(err, emsgs['current_password']['max']);
    }
    else if (vr === 'success') {
        remove_frm_err(err);
    };
};

function verify_new_password() {
    var err = 'new-password-err';
    var vr = validate_new_password().status;
    if (vr === 'null') {
        set_frm_err(err, emsgs['new_password']['required']);
    }
    else if (vr === 'min-error') {
        set_frm_err(err, emsgs['new_password']['min']);
    }
    else if (vr === 'l-error') {
        set_frm_err(err, emsgs['new_password']['max']);
    }
    else if (vr === 'success') {
        remove_frm_err(err);
    };
};

add_frm_inp_evntltnr('current-password', verify_current_password);
add_frm_inp_evntltnr('new-password', verify_new_password);
function submit_form(e) {
    e.preventDefault();
    if (validate_current_password().status !== 'success') {
        document.getElementById('current-password').focus();
        verify_current_password();
    }
    else if (validate_new_password().status !== 'success') {
        document.getElementById('new-password').focus();
        verify_new_password();
    }
    else{
        document.getElementById('frm').submit();
    };
};
document.getElementById('frm-submit-btn').disabled = false;
document.getElementById('frm-submit-btn').addEventListener('click', submit_form);