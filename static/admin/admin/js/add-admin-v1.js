var emsgs = {
    'name': {
        'required': 'Please enter name',
        'max': 'Name should not exceed 50 characters'
    },
    'username': {
        'required': 'Please enter username',
        'max': 'Userame should not exceed 50 characters'
    },
    'password': {
        'required': 'Please enter password',
        'min': 'Minimum 6 characters is required',
        'max': 'Password should not exceed 50 characters'
    },
    'phone': {
        'required': 'Please enter mobile number',
        'invalid-10': 'Please enter valid 10 digits mobile number',
        'invalid-start': 'Mobile number should starts with 6,7,8 or 9',
        'invalid': 'Please enter valid mobile number'
    },
    'email': {
        'invalid': 'Please enter valid email Id',
        'max': 'Email should not exceed 320 characters'
    },
    'city': {
        'max': 'City name should not exceed 100 characters'
    }
};

function validate_name() {
    return validate_string_length(document.getElementById('name').value, 50, 1);
};

function validate_username() {
    return validate_string_length(document.getElementById('username').value, 50, 1);
};

function validate_password() {
    return validate_string_length(document.getElementById('password').value, 20, 6);
};

function validate_phone() {
    var val = document.getElementById('phone').value;
    if (count_chars(val) == 0) {
        return { 'status': 'null' };
    }
    else if (!isInt(val)) {
        return { 'status': 'invalid-10' };
    }
    val = String(Number(val));
    if (val.length != 10) {
        return { 'status': 'invalid-10' };
    }
    else if (!['1', '6', '7', '8', '9'].includes(val[0])) {
        return { 'status': 'invalid-start' };
    }
    else {
        return { 'status': 'success' };
    };
};

function validate_email() {
    var val = document.getElementById('email').value;
    var email_pattern = /^([\w-]+(?:\.[\w-]+)*)@((?:[\w-]+\.)*\w[\w-]{0,66})\.([a-z]{2,6}(?:\.[a-z]{2})?)$/i;
    if (count_chars(val) === 0) {
        return { 'status': 'null' };
    }
    else if (val.length > 320) {
        return { 'status': 'l-error' };
    }
    else if (email_pattern.test(val)) {
        return { 'status': 'success' };
    }
    else {
        return { 'status': 'error' };
    };
};

function validate_city() {
    return validate_string_length(document.getElementById('city').value, 100, 1);
};

function verify_name() {
    var err = 'name-err';
    var vr = validate_name().status;
    if (vr === 'null') {
        set_frm_err(err, emsgs['name']['required']);
    }
    else if (vr === 'l-error') {
        set_frm_err(err, emsgs['name']['max']);
    }
    else if (vr === 'success') {
        remove_frm_err(err);
    };
};

function verify_username() {
    var err = 'username-err';
    var vr = validate_username().status;
    if (vr === 'null') {
        set_frm_err(err, emsgs['username']['required']);
    }
    else if (vr === 'l-error') {
        set_frm_err(err, emsgs['username']['max']);
    }
    else if (vr === 'success') {
        remove_frm_err(err);
    };
};

function verify_password() {
    var err = 'password-err';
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

function verify_phone() {
    var err = 'phone-err';
    var vr = validate_phone().status;
    if (vr === 'null') {
        set_frm_err(err, emsgs['phone']['required']);
    }
    else if (vr === 'invalid-start') {
        set_frm_err(err, emsgs['phone']['invalid-start']);
    }
    else if (vr === 'invalid-10') {
        set_frm_err(err, emsgs['phone']['invalid-10']);
    }
    else if (vr === 'invalid') {
        set_frm_err(err, emsgs['phone']['invalid']);
    }
    else if (vr === 'success') {
        remove_frm_err(err);
    };
};

function verify_email() {
    var err = 'email-err';
    var vr = validate_email().status;
    if (vr === 'l-error') {
        set_frm_err(err, emsgs['email']['max']);
    }
    else if (vr === 'error') {
        set_frm_err(err, emsgs['email']['invalid']);
    }
    else if (vr === 'success' || vr === 'null') {
        remove_frm_err(err);
    };
};

function verify_city() {
    var err = 'city-err';
    var vr = validate_city().status;
    if (vr === 'l-error') {
        set_frm_err(err, emsgs['city']['max']);
    }
    else if (vr === 'success' || vr === 'null') {
        remove_frm_err(err);
    };
};

add_frm_inp_evntltnr('name', verify_name);
add_frm_inp_evntltnr('username', verify_username);
add_frm_inp_evntltnr('password', verify_password);
add_frm_inp_evntltnr('phone', verify_phone);
add_frm_inp_evntltnr('email', verify_email);
add_frm_inp_evntltnr('city', verify_city);
function submit_form(e) {
    e.preventDefault();
    var email_vr = validate_email().status;
    var city_vr = validate_city().status;
    if (validate_name().status !== 'success') {
        document.getElementById('name').focus();
        verify_name();
    }
    else if (validate_username().status !== 'success') {
        document.getElementById('username').focus();
        verify_username();
    }
    else if (validate_password().status !== 'success') {
        document.getElementById('password').focus();
        verify_password();
    }
    else if (validate_phone().status !== 'success') {
        document.getElementById('phone').focus();
        verify_phone();
    }
    else if (email_vr !== 'null' && email_vr !== 'success') {
        document.getElementById('email').focus();
        verify_email();
    }
    else if (city_vr !== 'null' && city_vr !== 'success') {
        document.getElementById('city').focus();
        verify_city();
    }
    else{
        var permission_inps = document.querySelectorAll('#permissions-cnt input[type="checkbox"]');
        var permissions = [];
        for (var i = 0; i < permission_inps.length; i++) {
            if (permission_inps[i].checked) {
                permissions.push(permission_inps[i].value);
            };
        };
        document.querySelector('#permissions').value = JSON.stringify(permissions); 
        document.getElementById('frm').submit();
    };
};
document.getElementById('frm-submit-btn').disabled = false;
document.getElementById('frm-submit-btn').addEventListener('click', submit_form);