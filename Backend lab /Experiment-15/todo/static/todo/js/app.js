
document.addEventListener('DOMContentLoaded', function () {

    // Automatically focus on the task input field
    const taskInput = document.getElementById('title');

    if (taskInput) {
        taskInput.focus();
    }

    // Display a confirmation message before deleting a task
    const deleteForms = document.querySelectorAll('.delete-form');

    deleteForms.forEach(function (form) {
        form.addEventListener('submit', function (event) {
            const confirmed = confirm('Are you sure you want to delete this task?');

            if (!confirmed) {
                event.preventDefault();
            }
        });
    });

    console.log('Task Tracker JavaScript loaded successfully!');
});
