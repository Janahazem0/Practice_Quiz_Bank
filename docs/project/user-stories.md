# Practice Quiz Bank: User Stories and Acceptance Criteria

## PQB1-83 Create MCQ Questions (5 points)
As a TA, I want to create MCQ questions so that I can add practice material.

- **Given** I am logged in as a TA
- **When** I save a question with four options and one correct answer
- **Then** it appears in My Questions

## PQB1-84 Add Explanations to Questions (2 points)
As a TA, I want to add an explanation so that students learn why an answer is correct.

- **Given** I am creating a question
- **When** I leave the explanation empty and save
- **Then** the question is not saved and I am asked to complete every field

## PQB1-85 Tag Questions by Course and Week (3 points)
As a TA, I want to tag questions by course and week so that students can revise one topic.

- **Given** I am creating a question
- **When** I enter a week lower than 1
- **Then** the question is not saved and an error is shown

## PQB1-86 Save Questions as Draft (3 points)
As a TA, I want to save questions as drafts so that they stay hidden until reviewed.

- **Given** I am logged in as a TA
- **When** I save a new question
- **Then** its status is draft

## PQB1-87 View Questions for Review (3 points)
As an instructor, I want to see submitted questions so that I can review them.

- **Given** a TA has submitted a question
- **When** I open the review page
- **Then** the pending question and its author are listed

## PQB1-88 Approve or Reject Questions (5 points)
As an instructor, I want to approve or reject questions so that wrong content is not published.

- **Given** a question is pending
- **When** I approve or reject it
- **Then** its status becomes approved or rejected

## PQB1-89 Publish Approved Questions (3 points)
As an instructor, I want to publish approved questions so that students can use them.

- **Given** a question is approved
- **When** I publish it
- **Then** its status becomes published

## PQB1-90 Select Course and Week (2 points)
As a student, I want to select a course and week so that I practise a chosen topic.

- **Given** I am logged in as a student
- **When** I choose a course and week with 10 published questions
- **Then** a quiz for that course and week starts

## PQB1-91 Generate Random 10-Question Quiz (8 points)
As a student, I want to get a random 10-question quiz so that each attempt gives me practice.

- **Given** fewer than 10 questions are published for the topic
- **When** I start a quiz
- **Then** no quiz starts and I am told 10 are needed

## PQB1-92 Answer Quiz Questions (5 points)
As a student, I want to answer each question so that I can test my knowledge.

- **Given** I have an active quiz with time remaining
- **When** I submit with a question unanswered
- **Then** I am asked to answer every question

## PQB1-93 Submit Quiz (3 points)
As a student, I want to submit my quiz so that it can be scored.

- **Given** I have answered all 10 questions
- **When** I submit the quiz
- **Then** the attempt is marked completed

## PQB1-94 Calculate and View Quiz Score (3 points)
As a student, I want to see my score so that I can measure my performance.

- **Given** I answered 7 of 10 correctly
- **When** I submit the quiz
- **Then** the result shows 70%

## PQB1-95 Review Answer Explanations (3 points)
As a student, I want to review explanations so that I learn from mistakes.

- **Given** I completed a quiz
- **When** I view the result
- **Then** each question shows my answer, the correct answer and the explanation

## PQB1-96 View Quiz History by Topic (5 points)
As a student, I want to view my history by topic so that I can track my revision.

- **Given** I completed quizzes
- **When** I open Quiz History
- **Then** each attempt shows its course, week and score

## PQB1-97 View Previous Quiz Attempt Details (5 points)
As a student, I want to open a previous attempt so that I can review it again.

- **Given** I am on Quiz History
- **When** I choose View attempt details
- **Then** that attempt's questions and answers are shown
