async function delete_gallary_group(group_id, elem) {
    if (window.confirm('Are you sure, you wants to delete this group?')){
        elem.disabled = true;
        elem.innerText = 'Please wait...';
        var xhr = await xhr_request('POST', '/api/admin/gallary-group/delete/', JSON.stringify({
            'group_id':group_id
        }), {'Content-Type':'application/json', 'x-csrftoken':getcookie('csrftoken')});
        if (xhr.success && xhr.status === 200) {
            var resp = JSON.parse(xhr.response);
            if (resp.success) {
                document.querySelector(`tr[data-group-id="${group_id}"]`).remove();
                if (!document.querySelector('tr[data-group-id]')) {
                    window.location.reload();
                };
            }
            else if (resp.error) {
                elem.disabled = false;
                elem.innerText = 'Delete';
                window.alert('There was some error. Try again!')
            }
            else {
                window.location.reload();
            };
        }
        else{
            elem.disabled = false;
            elem.innerText = 'Delete';
            window.alert('There was some error. Try again!');
        };
    };
};