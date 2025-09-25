var emsgs = {
    'title': {
        'required': 'Please enter title',
        'max': 'Title should not exceed 100 characters'
    },
    'slug': {
        'required': 'Please enter slug',
        'invalid': 'Slug should not exceed 100 characters',
        'max': 'Slug should not exceed 100 characters'
    },
    'image':{
        'required': 'Please select image',
        'invalid-extension': 'jpg / jpeg / gif / png / bmp / tif / tiff / jfif format allowed only'
    },
    'content': {
        'required': 'Please enter content'
    }
};

function validate_title() {
    return validate_string_length(document.getElementById('title').value, 100, 1);
};

function validate_slug() {
    var val = document.getElementById('slug').value;
    var vr = validate_string_length(val, 100, 1);
    if (vr === 'success') {
        if (val.includes(' ') || val.includes('\n') || val.includes('\t')) {
           return {'status':'error'}; 
        };
    }
    return vr;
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

function verify_slug() {
    var err = 'slug-err';
    var vr = validate_slug().status;
    if (vr === 'null') {
        set_frm_err(err, emsgs['slug']['required']);
    }
    else if (vr === 'error') {
        set_frm_err(err, emsgs['slug']['invalid']);
    }
    else if (vr === 'l-error') {
        set_frm_err(err, emsgs['slug']['max']);
    }
    else if (vr === 'success') {
        remove_frm_err(err);
    };
};

function verify_img() {
    var err = 'img-err';
    var vr = validate_img().status;
    if (vr === 'null') {
        set_frm_err(err, emsgs['file']['required']);
    }
    else if (vr === 'invalid-extension') {
        window.alert(emsgs['file']['invalid-extension']);
        document.querySelector('#file').value = '';
    };
};

function verify_content() {
    var vr = validate_content().status;
    if (vr === 'null') {
        window.alert(emsgs['content']['required']);
    };
};

add_frm_inp_evntltnr('title', verify_title);
add_frm_inp_evntltnr('slug', verify_slug);
add_frm_inp_evntltnr('img', verify_img);
add_frm_inp_evntltnr('content', verify_content);
function submit_form(e) {
    e.preventDefault();
    var img_vr = validate_img().status;
    if (validate_title().status !== 'success') {
        document.getElementById('title').focus();
        verify_title();
    }
    else if (validate_slug().status !== 'success') {
        document.getElementById('slug').focus();
        verify_slug();
    }
    else if (img_vr !== 'null' && img_vr !== 'success') {
        verify_img();
    }
    else if (validate_content().status !== 'success') {
        verify_content();
    }
    else {
        document.getElementById('frm').submit();
    };
};
document.getElementById('frm-submit-btn').disabled = false;
document.getElementById('frm-submit-btn').addEventListener('click', submit_form);