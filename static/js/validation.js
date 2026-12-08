// Task 2(e): no field should be left empty
document.getElementById('studentForm').addEventListener('submit', function (event) {
    var fields = ['name', 'subject', 'batch_time', 'phone'];
    var labels = ['Name', 'Subject', 'Batch Time', 'Phone Number'];
    var error = document.getElementById('errorMsg');
    error.textContent = '';

    for (var i = 0; i < fields.length; i++) {
        var box = document.getElementById(fields[i]);
        box.classList.remove('invalid');
        if (box.value.trim() === '') {
            error.textContent = labels[i] + ' cannot be empty.';
            box.classList.add('invalid');
            box.focus();
            event.preventDefault();   // stop the form from submitting
            return;
        }
    }
});
