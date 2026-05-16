

document.addEventListener('DOMContentLoaded', function() {
    var elems = document.querySelectorAll('.datepicker');
    var options = document.querySelectorAll('options');
    var instances = M.Datepicker.init(elems, options);
});