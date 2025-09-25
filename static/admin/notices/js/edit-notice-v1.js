var emsgs = {
    'title': {
        'required': 'Please enter title',
        'max': 'Title should not exceed 100 characters'
    },
    'content': {
        'required': 'Please enter notice'
    }
};

function validate_title() {
    return validate_string_length(document.getElementById('title').value, 100, 1);
};

function validate_content() {
    if (count_chars(document.getElementById('content').value) === 0) {
        return {'status':'null'};
    }
    else{
        return {'status':'success'};
    };
};

function verify_title() {
    var err = 'title-err';
    var vr = validate_title().status;
    if (vr === 'null') {
        set_frm_err(err, emsgs['title']['required']);
    }
    else if (vr === 'l-error') {
        set_frm_err(err, emsgs['title']['max']);
    }
    else if (vr === 'success') {
        remove_frm_err(err);
    };
};

function verify_content() {
    var vr = validate_content().status;
    if (vr === 'null') {
        window.alert(emsgs['content']['required']);
    };
};

add_frm_inp_evntltnr('title', verify_title);
add_frm_inp_evntltnr('content', verify_content);
function submit_form(e) {
    e.preventDefault();
    if (validate_title().status !== 'success') {
        document.getElementById('title').focus();
        verify_title();
    }
    else if (validate_content().status != 'success') {
        verify_content();
    }
    else{
        document.getElementById('frm').submit();
    };
};
document.getElementById('frm-submit-btn').disabled = false;
document.getElementById('frm-submit-btn').addEventListener('click', submit_form);