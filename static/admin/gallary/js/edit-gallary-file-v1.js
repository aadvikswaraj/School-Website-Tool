var emsgs = {
    'title': {
        'required': 'Please enter title',
        'max': 'Title should not exceed 100 characters'
    },
    'group': {
        'required': 'Please select gallary group'
    },
    'file':{
        'required': 'Please select file',
        'invalid-extension': 'jpg / jpeg / gif / png / bmp / tif / tiff / jfif / mov / mp4 / webm / ogg format allowed only'
    }
};

function validate_title() {
    return validate_string_length(document.getElementById('title').value, 100, 1);
};

function validate_group() {
    if (count_chars(document.getElementById('group').value) === 0) {
        return { 'status': 'null' };
    }
    else {
        return { 'status': 'success' };
    };
};

function validate_file() {
    var allowed_file_formats = ['jpg', 'jpeg', 'gif', 'png', 'bmp', 'tif', 'tiff', 'jfif', 'mov', 'mp4', 'webm', 'ogg'];
    var inp = document.querySelector('#file');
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

function verify_group() {
    var err = 'group-err';
    var vr = validate_group().status;
    if (vr === 'null') {
        set_frm_err(err, emsgs['group']['required']);
    }
    else if (vr === 'success') {
        remove_frm_err(err);
    };
};

function verify_file() {
    var err = 'file-err';
    var vr = validate_file().status;
    if (vr === 'null') {
        set_frm_err(err, emsgs['file']['required']);
    }
    else if (vr === 'invalid-extension') {
        window.alert(emsgs['file']['invalid-extension']);
        document.querySelector('#file').value = '';
    };
};

add_frm_inp_evntltnr('title', verify_title);
add_frm_inp_evntltnr('group', verify_group);
add_frm_inp_evntltnr('file', verify_file);
function submit_form(e) {
    e.preventDefault();
    if (validate_title().status !== 'success') {
        document.getElementById('title').focus();
        verify_title();
    }
    else if (validate_group().status !== 'success') {
        document.getElementById('group').focus();
        verify_group();
    }
    else if (validate_file().status !== 'success') {
        verify_file();
    }
    else {
        document.getElementById('frm').submit();
    };
};
document.getElementById('frm-submit-btn').disabled = false;
document.getElementById('frm-submit-btn').addEventListener('click', submit_form);