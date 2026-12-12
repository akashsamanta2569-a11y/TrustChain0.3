const studentInput = document.getElementById("student");
const courseInput = document.getElementById("course");
const issuerInput = document.getElementById("issuer");

function updatePreview(input, previewId, fallback) {
    if (!input) return;
    const preview = document.getElementById(previewId);
    input.addEventListener("input", () => {
        preview.textContent = input.value.trim() || fallback;
    });
}

updatePreview(studentInput, "previewStudent", "Student Name");
updatePreview(courseInput, "previewCourse", "Course Name");
updatePreview(issuerInput, "previewIssuer", "Issuing Institution");