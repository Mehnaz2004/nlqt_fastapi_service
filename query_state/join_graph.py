# query_state/join_graph.py

JOIN_GRAPH = {
    "streams": {
        "courses": "streams.stream_id = courses.stream_id",
        "exams": "streams.stream_id = exams.stream_id"
    },

    "courses": {
        "streams": "courses.stream_id = streams.stream_id",
        "specializations": "courses.course_id = specializations.course_id",
        "college_courses": "courses.course_id = college_courses.course_id",
        "cutoffs": "courses.course_id = cutoffs.course_id"
    },

    "specializations": {
        "courses": "specializations.course_id = courses.course_id",
        "college_specializations": "specializations.specialization_id = college_specializations.specialization_id",
        "cutoffs": "specializations.specialization_id = cutoffs.specialization_id"
    },

    "exams": {
        "streams": "exams.stream_id = streams.stream_id",
        "college_exams": "exams.exam_id = college_exams.exam_id",
        "cutoffs": "exams.exam_id = cutoffs.exam_id"
    },

    "colleges": {
        "college_courses": "colleges.college_id = college_courses.college_id",
        "college_exams": "colleges.college_id = college_exams.college_id",
        "college_specializations": "colleges.college_id = college_specializations.college_id",
        "college_ratings": "colleges.college_id = college_ratings.college_id",
        "placements": "colleges.college_id = placements.college_id",
        "cutoffs": "colleges.college_id = cutoffs.college_id"
    },

    "college_courses": {
        "colleges": "college_courses.college_id = colleges.college_id",
        "courses": "college_courses.course_id = courses.course_id"
    },

    "college_exams": {
        "colleges": "college_exams.college_id = colleges.college_id",
        "exams": "college_exams.exam_id = exams.exam_id"
    },

    "college_specializations": {
        "colleges": "college_specializations.college_id = colleges.college_id",
        "courses": "college_specializations.course_id = courses.course_id",
        "specializations": "college_specializations.specialization_id = specializations.specialization_id"
    },

    "college_ratings": {
        "colleges": "college_ratings.college_id = colleges.college_id"
    },

    "placements": {
        "colleges": "placements.college_id = colleges.college_id"
    },

    "cutoffs": {
        "colleges": "cutoffs.college_id = colleges.college_id",
        "courses": "cutoffs.course_id = courses.course_id",
        "specializations": "cutoffs.specialization_id = specializations.specialization_id",
        "exams": "cutoffs.exam_id = exams.exam_id"
    }
}
