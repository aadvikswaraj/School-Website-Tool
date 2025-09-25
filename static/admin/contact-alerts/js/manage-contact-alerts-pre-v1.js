async function mark_msg_seen(contact_id, elem) {
    elem.disabled = true;
    elem.innerText = 'Please wait...';
    var xhr = await xhr_request('POST', '/api/admin/contact-alert/mark-seen/', JSON.stringify({
        'contact_id':contact_id
    }), {'Content-Type':'application/json', 'x-csrftoken':getcookie('csrftoken')});
    if (xhr.success && xhr.status === 200) {
        var resp = JSON.parse(xhr.response);
        if (resp.success) {
            elem.innerText = 'Message Seen';
        }
        else if (resp.error) {
            elem.innerText = 'Mark as Read';
            elem.disabled = false;
            window.alert('There was some error. Try again!');
        }
        else {
            window.location.reload();
        };
    }
    else{
        elem.innerText = 'Mark as Read';
        elem.disabled = false;
        window.alert('There was some error. Try again!');
    };
};