async function mark_enquiry_seen(enquiry_id, elem) {
    elem.disabled = true;
    elem.innerText = 'Please wait...';
    var xhr = await xhr_request('POST', '/api/admin/admission-enquiry/mark-seen/', JSON.stringify({
        'enquiry_id':enquiry_id
    }), {'Content-Type':'application/json', 'x-csrftoken':getcookie('csrftoken')});
    if (xhr.success && xhr.status === 200) {
        var resp = JSON.parse(xhr.response);
        if (resp.success) {
            elem.innerText = 'Enquiry Seen';
        }
        else if (resp.error) {
            elem.disabled = false;
            elem.innerText = 'Mark as Read';
            window.alert('There was some error. Try again!');
        }
        else {
            window.location.reload();
        };
    }
    else{
        elem.disabled = false;
        elem.innerText = 'Mark as Read';
        window.alert('There was some error. Try again!');
    };
};