var emsgs = {
    'timing': {
        'required': 'Please enter school timing',
        'max': 'School timing should not exceed 100 characters'
    },
    'phone': {
        'required': 'Please enter phone no.',
        'invalid-10': 'Please enter valid 10 digits phone no.',
        'invalid-start': 'Phone no. should starts with 1,6,7,8 or 9',
        'invalid': 'Please enter valid phone no.'
    },
    'fax': {
        'required': 'Please enter fax no.',
        'invalid-10': 'Please enter valid 10 digits fax no.',
        'invalid-start': 'Fax no. should starts with 1,6,7,8 or 9',
        'invalid': 'Please enter valid fax no.'
    },
    'email': {
        'invalid': 'Please enter valid email Id',
        'max': 'Email should not exceed 320 characters'
    },
    'url': {
        'required': 'Please enter URL',
        'max': 'URL should not exceed 500 characters'
    }
};

function validate_timing() {
    return validate_string_length(document.getElementById('timing').value, 100, 1);
};

function validate_phone() {
    var val = document.getElementById('phone').value;
    if (count_chars(val) === 0) {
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

function validate_fax() {
    var val = document.getElementById('fax').value;
    if (count_chars(val) === 0) {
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

function validate_pay_fees_url() {
    return validate_string_length(document.getElementById('pay-fees-url').value, 500, 1);
};

function validate_fb_url() {
    return validate_string_length(document.getElementById('fb').value, 500, 1);
};

function validate_yt_url() {
    return validate_string_length(document.getElementById('yt').value, 500, 1);
};

function validate_instagram_url() {
    return validate_string_length(document.getElementById('instagram').value, 500, 1);
};

function validate_twitter_url() {
    return validate_string_length(document.getElementById('twitter').value, 500, 1);
};

function verify_timing() {
    var err = 'timing-err';
    var vr = validate_timing().status;
    if (vr === 'null') {
        set_frm_err(err, emsgs['timing']['required']);
    }
    else if (vr === 'l-error') {
        set_frm_err(err, emsgs['timing']['max']);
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
    if (vr === 'null') {
        set_frm_err(err, emsgs['email']['max']);
    }
    else if (vr === 'l-error') {
        set_frm_err(err, emsgs['email']['max']);
    }
    else if (vr === 'error') {
        set_frm_err(err, emsgs['email']['invalid']);
    }
    else if (vr === 'success') {
        remove_frm_err(err);
    };
};

function verify_fax() {
    var err = 'fax-err';
    var vr = validate_fax().status;
    if (vr === 'null') {
        set_frm_err(err, emsgs['fax']['required']);
    }
    else if (vr === 'invalid-start') {
        set_frm_err(err, emsgs['fax']['invalid-start']);
    }
    else if (vr === 'invalid-10') {
        set_frm_err(err, emsgs['fax']['invalid-10']);
    }
    else if (vr === 'invalid') {
        set_frm_err(err, emsgs['fax']['invalid']);
    }
    else if (vr === 'success') {
        remove_frm_err(err);
    };
};

function verify_pay_fees_url() {
    var err = 'pay-fees-url-err';
    var vr = validate_pay_fees_url().status;
    if (vr === 'null') {
        set_frm_err(err, emsgs['url']['required']);
    }
    else if (vr === 'l-error') {
        set_frm_err(err, emsgs['url']['max']);
    }
    else if (vr === 'success') {
        remove_frm_err(err);
    };
};

function verify_fb_url() {
    var err = 'fb-err';
    var vr = validate_fb_url().status;
    if (vr === 'l-error') {
        set_frm_err(err, emsgs['url']['max']);
    }
    else if (vr === 'null' || vr === 'success') {
        remove_frm_err(err);
    };
};

function verify_yt_url() {
    var err = 'yt-err';
    var vr = validate_yt_url().status;
    if (vr === 'l-error') {
        set_frm_err(err, emsgs['url']['max']);
    }
    else if (vr === 'null' || vr === 'success') {
        remove_frm_err(err);
    };
};

function verify_instagram_url() {
    var err = 'instagram-err';
    var vr = validate_instagram_url().status;
    if (vr === 'l-error') {
        set_frm_err(err, emsgs['url']['max']);
    }
    else if (vr === 'null' || vr === 'success') {
        remove_frm_err(err);
    };
};

function verify_twitter_url() {
    var err = 'twitter-err';
    var vr = validate_twitter_url().status;
    if (vr === 'l-error') {
        set_frm_err(err, emsgs['url']['max']);
    }
    else if (vr === 'null' || vr === 'success') {
        remove_frm_err(err);
    };
};

add_frm_inp_evntltnr('timing', verify_timing);
add_frm_inp_evntltnr('phone', verify_phone);
add_frm_inp_evntltnr('email', verify_email);
add_frm_inp_evntltnr('pay-fees-url', verify_pay_fees_url);
add_frm_inp_evntltnr('fax', verify_fax);
add_frm_inp_evntltnr('fb', verify_fb_url);
add_frm_inp_evntltnr('fb', verify_fb_url);
add_frm_inp_evntltnr('yt', verify_yt_url);
add_frm_inp_evntltnr('instagram', verify_instagram_url);
add_frm_inp_evntltnr('twitter', verify_twitter_url);
function submit_form(e) {
    e.preventDefault();
    var pay_fees_url_vr = validate_pay_fees_url().status;
    var fb_url_vr = validate_fb_url().status;
    var yt_url_vr = validate_yt_url().status;
    var instagram_url_vr = validate_instagram_url().status;
    var twitter_url_vr = validate_twitter_url().status;
    if (validate_phone().status !== 'success') {
        document.getElementById('phone').focus();
        verify_phone();
    }
    if (validate_email().status !== 'success') {
        document.getElementById('email').focus();
        verify_email();
    }
    if (validate_fax().status !== 'success') {
        document.getElementById('fax').focus();
        verify_fax();
    }
    else if (pay_fees_url_vr !== 'null' && pay_fees_url_vr !== 'success') {
        document.getElementById('fb').focus();
        verify_pay_fees_url();
    }
    else if (fb_url_vr !== 'null' && fb_url_vr !== 'success') {
        document.getElementById('fb').focus();
        verify_fb_url();
    }
    else if (yt_url_vr !== 'null' && yt_url_vr !== 'success') {
        document.getElementById('yt').focus();
        verify_yt_url();
    }
    else if (instagram_url_vr !== 'null' && instagram_url_vr !== 'success') {
        document.getElementById('instagram').focus();
        verify_instagram_url();
    }
    else if (twitter_url_vr !== 'null' && twitter_url_vr !== 'success') {
        document.getElementById('twitter').focus();
        verify_twitter_url();
    }
    else if (validate_pay_fees_url().status !== 'success') {
        document.getElementById('pay-fees-url').focus();
        verify_pay_fees_url();
    }
    else {
        document.getElementById('frm').submit();
    };
};
document.getElementById('frm-submit-btn').disabled = false;
document.getElementById('frm-submit-btn').addEventListener('click', submit_form);