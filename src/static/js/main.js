// $(document).ready(function () {

//   $('#myform').submit(function (e) {
//     e.preventDefault();
//   });

//   $('#alert_email_checkbox').change(function () {
//     $.post('/submit', {
//       alert_email_checkbox: $(this).is(':checked'),
//       alert_email_textbox: $('#alert_email_textbox').val()
//     });
//   });

// });

// function upload_file(){
//   $.ajax({
//     type:'POST',
//     url:'/submit',
//     data:new FormData($('#myform')[0]),
//     processData:false,
//     contentType:false
//   });
// }

// function video_inference(){
//   $.post('/submit',{inference_video_button:'true'});
// }

// function live_inference(){
//   $.post('/submit',{
//     live_inference_button:'true',
//     live_inference_textbox:$('#ip_address_textbox').val()
//   });
// }

// function download_file(){
//   $.post('/submit',{download_button:'True'});
// }

$(document).ready(function () {

    // stop form auto submit
    $('#myform').on('submit', function (e) {
        e.preventDefault();
    });

    // email alert toggle
    $('#alert_email_checkbox').on('change', function () {
        $.post('/submit', {
            alert_email_checkbox: $(this).is(':checked'),
            alert_email_textbox: $('#alert_email_textbox').val()
        });
    });

});

function upload_file() {
    $.ajax({
        url: '/submit',
        type: 'POST',
        data: new FormData(document.getElementById('myform')),
        processData: false,
        contentType: false,
        success: function () {
            console.log("Video uploaded");
        }
    });
}

function video_inference() {
    $.post('/submit', {
        inference_video_button: true
    });
}

function live_inference() {
    $.post('/submit', {
        live_inference_button: true,
        live_inference_textbox: $('#ip_address_textbox').val()
    });
}

function download_file() {
    $.post('/submit', {
        download_button: true
    });
}
