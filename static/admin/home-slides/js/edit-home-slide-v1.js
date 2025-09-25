var emsgs = {
    'title': {
        'required': 'Please enter title',
        'max': 'Title should not exceed 100 characters'
    },
    'image':{
        'required': 'Please select image',
        'invalid-extension': 'jpg / jpeg / gif / png / bmp / tif / tiff / jfif format allowed only'
    },
    'url': {
        'max': 'URL should not exceed 500 characters'
    }
};

function validate_title() {
    return validate_string_length(document.getElementById('title').value, 100, 1);
};

function validate_img() {
    var allowed_file_formats = ['jpg', 'jpeg', 'gif', 'png', 'bmp', 'tif', 'tiff', 'jfif'];
    var inp = document.querySelector('#img');
    if (inp.files.length == 0) {
        if (inp.getAttribute('data-file') === 'yes') {
            return { 'status': 'success' };
        }
        else {
            return { 'status': 'null' };
        };
    }
    else if (!allowed_file_formats.includes(inp.files[0].name.split('.').pop().toLowerCase())) {
        return { 'status': 'invalid-extension' };
    }
    else {
        return { 'status': 'success' };
    };
};

function validate_url() {
    return validate_string_length(document.getElementById('url').value, 500, 1);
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

function verify_img() {
    var err = 'img-err';
    var vr = validate_img().status;
    if (vr === 'null') {
        set_frm_err(err, emsgs['image']['required']);
    }
    else if (vr === 'invalid-extension') {
        window.alert(emsgs['file']['invalid-extension']);
        document.querySelector('#img').value = '';
    };
};

function verify_url() {
    var err = 'url-err';
    var vr = validate_url().status;
    if (vr === 'l-error') {
        set_frm_err(err, emsgs['url']['max']);
    }
    else if (vr === 'null' || vr === 'success') {
        remove_frm_err(err);
    };
};

add_frm_inp_evntltnr('title', verify_title);
add_frm_inp_evntltnr('img', verify_img);
add_frm_inp_evntltnr('url', verify_url);
function submit_form(e) {
    e.preventDefault();
    var url_vr = validate_url().status;
    if (validate_title().status !== 'success') {
        document.getElementById('title').focus();
        verify_title();
    }
    else if (validate_img().status !== 'success') {
        verify_img();
    }
    else if (url_vr !== 'null' && url_vr !== 'success') {
        verify_url();
    }
    else {
        document.getElementById('frm').submit();
    };
};
document.getElementById('frm-submit-btn').disabled = false;
document.getElementById('frm-submit-btn').addEventListener('click', submit_form);