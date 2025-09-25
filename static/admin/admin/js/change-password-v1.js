var emsgs = {
    'password': {
        'required': 'Please enter new password',
        'min': 'Minimum 6 characters is required',
        'max': 'Password should not exceed 50 characters'
    }
};

function validate_password() {
    return validate_string_length(document.getElementById('new-password').value, 20, 6);
};

function verify_password() {
    var err = 'new-password-err';
    var vr = validate_password().status;
    if (vr === 'null') {
        set_frm_err(err, emsgs['password']['required']);
    }
    else if (vr === 'min-error') {
        set_frm_err(err, emsgs['password']['min']);
    }
    else if (vr === 'l-error') {
        set_frm_err(err, emsgs['password']['max']);
    }
    else if (vr === 'success') {
        remove_frm_err(err);
    };
};

add_frm_inp_evntltnr('new-password', verify_password);
function submit_form(e) {
    e.preventDefault();
    if (validate_password().status !== 'success') {
        document.getElementById('new-password').focus();
        verify_password();
    }
    else{
        document.getElementById('frm').submit();
    };
};
document.getElementById('frm-submit-btn').disabled = false;
document.getElementById('frm-submit-btn').addEventListener('click', submit_form);