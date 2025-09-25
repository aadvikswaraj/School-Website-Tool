async function logout_session(session_id, elem) {
    if (window.confirm('Are you sure, you wants to logout this session?')){
        elem.disabled = true;
        elem.innerText = 'Please wait...';
        var xhr = await xhr_request('POST', '/api/admin/admin/session/logout/', JSON.stringify({
            'session_id':session_id
        }), {'Content-Type':'application/json', 'x-csrftoken':getcookie('csrftoken')});
        if (xhr.success && xhr.status === 200) {
            var resp = JSON.parse(xhr.response);
            if (resp.success) {
                document.querySelector(`tr[data-session-id="${session_id}"]`).remove();
            }
            else if (resp.error) {
                elem.disabled = false;
                elem.innerText = 'Logout';
                window.alert('There was some error. Try again!')
            }
            else {
                window.location.reload();
            };
        }
        else{
            elem.disabled = false;
            elem.innerText = 'Logout';
            window.alert('There was some error. Try again!');
        };
    };
};