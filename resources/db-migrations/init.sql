CREATE TABLE questions (
    question_id INT NOT NULL AUTO_INCREMENT,
    title VARCHAR(100) NOT NULL,

    PRIMARY KEY (question_id)
);

CREATE TABLE question_options (
    option_id INT NOT NULL AUTO_INCREMENT,
    question_id INT NOT NULL,
    option_text VARCHAR(300) NOT NULL,

    PRIMARY KEY (option_id),
    UNIQUE (question_id,option_id),

    FOREIGN KEY (question_id)
        REFERENCES questions(question_id)
        ON DELETE CASCADE
);

CREATE TABLE answers (
    answer_id INT NOT NULL AUTO_INCREMENT,
    user_id INT NOT NULL,
    question_id INT NOT NULL,
    option_id INT NOT NULL,

    PRIMARY KEY (answer_id),
    UNIQUE (user_id,question_id),

    FOREIGN KEY (question_id,option_id)
        REFERENCES question_options(question_id,option_id)
        ON DELETE CASCADE
);