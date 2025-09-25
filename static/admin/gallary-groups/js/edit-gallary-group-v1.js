var emsgs = {
    'title': {
        'required': 'Please enter title',
        'max': 'Title should not exceed 100 characters'
    },
    'only_for': {
        'required': 'Please select atleast one only for (gallary type)'
    }
};

function validate_title() {
    return validate_string_length(document.getElementById('title').value, 100, 1);
};

function validate_only_for() {
    var inps = document.querySelectorAll('#only-for-cnt input[type="checkbox"]');
    for (var i = 0; i < inps.length; i++) {
        if (inps[i].checked) {
            return {'status':'success'};
        };  
    };
    return {'status':'null'};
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

function verify_only_for() {
    var vr = validate_only_for().status;
    if (vr === 'null') {
        window.alert(emsgs['only_for']['required']);
    };
};

add_frm_inp_evntltnr('title', verify_title);
function submit_form(e) {
    e.preventDefault();
    if (validate_title().status !== 'success') {
        document.getElementById('title').focus();
        verify_title();
    }
    else if (validate_only_for().status != 'success') {
        verify_only_for();
    }
    else {
        var only_for_inps = document.querySelectorAll('#only-for-cnt input[type="checkbox"]');
        var only_for = [];
        for (var i = 0; i < only_for_inps.length; i++) {
            if (only_for_inps[i].checked) {
                only_for.push(only_for_inps[i].value);
            };
        };
        document.querySelector('#only_for').value = JSON.stringify(only_for);
        document.getElementById('frm').submit();
    };
};
document.getElementById('frm-submit-btn').disabled = false;
document.getElementById('frm-submit-btn').addEventListener('click', submit_form);