var emsgs = {
    'student_name': {
        'required': 'Please enter student name',
        'max': 'Student name should not exceed 100 characters'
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
    }
};

function validate_student_name() {
    return validate_string_length(document.getElementById('student-name').value, 100, 1);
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

function verify_student_name() {
    var err = 'student-name-err';
    var vr = validate_student_name().status;
    if (vr === 'null') {
        set_frm_err(err, emsgs['student_name']['required']);
    }
    else if (vr === 'l-error') {
        set_frm_err(err, emsgs['student_name']['max']);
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

add_frm_inp_evntltnr('student-name', verify_student_name);
add_frm_inp_evntltnr('phone', verify_phone);
add_frm_inp_evntltnr('email', verify_email);
async function submit_form(e) {
    e.preventDefault();
    var student_name = document.getElementById('student-name');
    var phone = document.getElementById('phone');
    var email = document.getElementById('email');
    var email_vr = validate_email().status;
    if (validate_student_name().status !== 'success') {
        student_name.focus();
        verify_student_name();
    }
    else if (validate_phone().status != 'success') {
        phone.focus();
        verify_phone();
    }
    else if (email_vr != 'null' && email_vr != 'success') {
        email.focus();
        verify_email();
    }
    else {
        var submit_btn = document.querySelector('#frm-submit-btn');
        document.getElementById('frm-submit-btn').disabled = true;
        submit_btn.innerText = 'Please wait...';
        var xhr = await xhr_request('POST', '/api/admission-enquiry/', JSON.stringify({
            'student_name':student_name.value,
            'grade':document.getElementById('grade').value,
            'phone':phone.value,
            'email':email.value
        }), {'Content-Type':'application/json', 'x-csrftoken':getcookie('csrftoken')});
        document.getElementById('frm-submit-btn').disabled = false;
        submit_btn.innerText = 'Submit';
        if (xhr.success && xhr.status === 200) {
            var resp = JSON.parse(xhr.response);
            if (resp.success) {
                window.alert('Enquiry has been sent successfully!\nYou will be contacted soon...');
                setTimeout(() => {
                    window.location.href = '/';
                }, 0);
            }
            else if (resp.error) {
                window.alert('There was some error. Try again!');
            }
            else {
                window.location.reload();
            };
        }
        else{
            window.alert('There was some error. Try again!');
        };
    };
};
document.getElementById('frm-submit-btn').disabled = false;
document.getElementById('frm-submit-btn').addEventListener('click', submit_form);