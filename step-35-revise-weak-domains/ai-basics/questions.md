# AI basics: 40 revision questions

> 🤖 Claude-written for the bootcamp, December 2026. The keys haven't been checked by an expert yet: if one looks wrong, check the source it names and raise an issue.

Forty questions on Domain 1 of CompTIA SecAI+ (CY0-001), *Basic AI concepts related to cybersecurity*, which is 17% of that exam and of PCCD-F Paper S. They follow the exam's own three objectives: **1.1** AI types and techniques (questions 1 to 16), **1.2** data security for AI (17 to 28) and **1.3** security through the AI life cycle (29 to 40). They are for learning, so they aren't timed or graded, and none comes from a real exam.

Ask your agent: *"Use the practice-questions skill on step-35-revise-weak-domains/ai-basics."* It asks them one at a time and explains each answer. Don't open `answers.md` first.

**1.** A hospital blocks logins with a list of rules its staff wrote. A vendor offers a system that works out the rules from past logins. What makes the vendor's system machine learning?

- A. It runs on faster servers than the list.
- B. It holds more rules than staff could write.
- C. It checks each login as it happens.
- D. It finds its patterns from data.

*Choose one.*

**2.** A telecom company flags any phone line whose daily calls are more than three standard deviations above its own average. Which approach is this?

- A. A large language model
- B. A generative adversarial network
- C. A reinforcement learning agent
- D. A statistical baseline

*Choose one.*

**3.** What sets deep learning apart from other machine learning?

- A. It uses neural networks with many layers.
- B. It works without any training data.
- C. It explains each decision in plain words.
- D. It is trained once and can't be changed.

*Choose one.*

**4.** In a transformer, what does the attention mechanism do?

- A. It keeps the user focused on one topic.
- B. It removes sensitive words from the input.
- C. It weighs how much each token matters to the others.
- D. It picks which of the servers should answer the request.

*Choose one.*

**5.** A clinic wants AI to sort support tickets into six groups on its own small server, with no data leaving the building. Which model is the better first choice?

- A. The largest hosted model available
- B. A model that generates images
- C. A generative adversarial network
- D. A small language model run locally

*Choose one.*

**6.** Two networks train together: one makes fake identity photos, the other tries to tell fake from real. What is this design called?

- A. A retrieval-augmented image generator
- B. A multi-agent transformer
- C. A generative adversarial network
- D. A federated learning group

*Choose one.*

**7.** One model labels an email as phishing or safe. Another writes a realistic training email for staff. Which statement is right?

- A. Both are generative, because both use text.
- B. Both are classifiers, because both use email.
- C. The first classifies and the second generates.
- D. The first generates and the second classifies.

*Choose one.*

**8.** A research team trains an agent to defend a simulated network. It gains points for stopping an attack and loses points for blocking real users. Which training method is this?

- A. Supervised learning
- B. Reinforcement learning
- C. Unsupervised learning
- D. Few-shot prompting

*Choose one.*

**9.** Five hospitals want one shared fraud model, but none may send patient records to the others. Which technique fits best?

- A. Data augmentation
- B. Federated learning
- C. Zero-shot prompting
- D. Model pruning

*Choose one.*

**10.** During training, accuracy on the training data keeps rising after each epoch, but accuracy on the validation data starts to fall. What is happening?

- A. The model needs more epochs.
- B. The learning has stopped completely.
- C. The model is overfitting.
- D. The validation data is being trained on.

*Choose one.*

**11.** A team keeps a validation set apart from the training set. What is it for?

- A. Giving the model extra examples to learn from
- B. Storing a backup copy of the training data
- C. Comparing versions of the model while it is being built
- D. Holding the records that were rejected during data cleansing

*Choose one.*

**12.** An engineer stores a model's weights as 4-bit numbers instead of 16-bit so that it fits on a laptop. What is this, and what is the usual cost?

- A. Pruning, with some loss of accuracy
- B. Fine-tuning, with a longer training time
- C. Tokenization, with a smaller vocabulary
- D. Quantization, with some loss of accuracy

*Choose one.*

**13.** To make a detection model smaller, a team removes the connections that add little to its answers. What is this called?

- A. Quantization
- B. Data cleansing
- C. Pruning
- D. Prompt chaining

*Choose one.*

**14.** An analyst's prompt includes three sample alerts, each with the right label, and then a new alert to label. Which technique is this?

- A. Zero-shot prompting
- B. Fine-tuning
- C. Supervised training
- D. Multi-shot prompting

*Choose one.*

**15.** In a bank's chat assistant, where should the developer put the assistant's role and standing instructions?

- A. In the user prompt
- B. In the training data
- C. In the vector store
- D. In the system prompt

*Choose one.*

**16.** A SOC gives every analyst one prompt template for alert summaries. What does the template mainly give the team?

- A. Summaries in a consistent form that can be compared
- B. Protection against every prompt injection
- C. A model that learns a little from each analyst who uses it
- D. Answers that no longer need to be checked

*Choose one.*

**17.** Before training a fraud model, an insurer removes duplicate claims, fixes broken dates and drops empty rows. Which step is this?

- A. Data lineage
- B. Data augmentation
- C. Data cleansing
- D. Data watermarking

*Choose one.*

**18.** A team checks a sample of its labelled alerts against the original case files to confirm that the labels are correct. What are they doing?

- A. Data verification
- B. Data balancing
- C. Model quantization
- D. Vector storage

*Choose one.*

**19.** An auditor asks which systems a training record passed through and what was changed at each stage. Which record answers this?

- A. The model's context window
- B. The data's lineage
- C. The data's class balance
- D. The model's system prompt

*Choose one.*

**20.** A school is offered a free set of labelled network traffic. It asks who collected it, when, and with what permission. What is it checking?

- A. The data's compression
- B. The data's provenance
- C. The data's dimensions
- D. The data's token count

*Choose one.*

**21.** A team saves a cryptographic hash of its approved training set and compares it just before each training run. What does a mismatch show?

- A. The model has started to drift in production.
- B. The data has changed since it was approved.
- C. The data was biased when it was collected.
- D. The training run used too many epochs.

*Choose one.*

**22.** An image model for a car park has few pictures taken at night. The team adds darkened copies of its daytime photos. Which technique is this?

- A. Data masking
- B. Data lineage
- C. Data minimisation
- D. Data augmentation

*Choose one.*

**23.** Only 1 in 1,000 card payments in a training set is fraud. A model that says "not fraud" every time is 99.9% accurate. What should the team do first?

- A. Release it, because its accuracy is already well above 99%.
- B. Remove the fraud cases as outliers.
- C. Rebalance the classes and measure recall on fraud.
- D. Raise the model's temperature setting.

*Choose one.*

**24.** Which of these is semi-structured data?

- A. A firewall log in JSON
- B. A recorded phone call
- C. A table with fixed columns
- D. A scanned paper letter

*Choose one.*

**25.** A company feeds customer emails and call recordings to an AI system. Why is personal data harder to find in these than in a database table?

- A. It is encrypted by the email system.
- B. It can appear anywhere, with no field to mark it.
- C. It is removed when a call is recorded.
- D. It is stored as numbers only.

*Choose one.*

**26.** A news agency adds a hidden, machine-readable signal to every image its AI makes. What does this help others to do?

- A. Recognise the image as AI-made
- B. Restore the image's original prompt
- C. Stop anyone from copying or editing it
- D. Prove that what it shows is true

*Choose one.*

**27.** A law firm's assistant uses RAG over all client files. A junior clerk asks about a case they may not see, and the assistant quotes it. What should be fixed?

- A. Tell the model in its system prompt to respect client privacy.
- B. Fine-tune the model on the firm's privacy policy.
- C. Shorten the documents before they are stored.
- D. Check the user's access rights when documents are retrieved.

*Choose one.*

**28.** A team says its vector store needs no protection because it holds "only embeddings, not text". What is wrong with this?

- A. Embeddings are readable words that are saved in another file format.
- B. Embeddings stop working when they are encrypted at rest.
- C. Embeddings change by themselves unless they are locked.
- D. Embeddings can reveal information about the text they came from.

*Choose one.*

**29.** A retailer's board wants "an AI project" but can't say what problem it should solve. What should come first?

- A. A business use case tied to the company's goals
- B. A comparison of the leading large language models
- C. A collection of all the company's data
- D. A trial in the busiest store

*Choose one.*

**30.** A team builds its malware classifier from samples posted on an open forum where anyone can upload and label files. What is the main life-cycle risk?

- A. The samples or labels may not be trustworthy.
- B. The model will be too large to deploy.
- C. The forum may ask for its files back.
- D. The training run may take too long to repeat each week.

*Choose one.*

**31.** While preparing data for a login-risk model, an engineer finds a column called "fraud confirmed by investigator". Why must it be left out of the inputs?

- A. It won't be known when the model has to decide.
- B. It makes the training file larger than it needs to be.
- C. It can only be read by the investigator.
- D. It is text, and models need numbers.

*Choose one.*

**32.** A bank wants to use a free model it found on a public model hub. What should happen before a developer loads it?

- A. Ask the model to list any unsafe behaviour it has.
- B. Check its publisher and hash, and scan the file.
- C. Fine-tune it so that it belongs to the bank.
- D. Load it on a developer's laptop to test it.

*Choose one.*

**33.** Two models are candidates for reading insurance claims. How should the insurer choose between them?

- A. Test both on its own unseen claims, against limits set beforehand.
- B. Pick the one with more parameters, as size decides the quality of answers.
- C. Pick the one with the higher public benchmark score.
- D. Let each model grade its own answers on past claims.

*Choose one.*

**34.** A hospital's alert-sorting model passed its tests. What is the safest way to put it into use?

- A. Switch every ward to it on the same night so that all stay consistent.
- B. Turn off the old process so that staff learn the new one.
- C. Wait until it makes no mistakes on any test.
- D. Run it beside the current process first, then expand in stages.

*Choose one.*

**35.** A fraud model scored well in testing. In its first live week, a team compares its decisions with investigators' findings. Which life-cycle activity is this?

- A. Data collection
- B. Business use case
- C. Validation
- D. Model selection

*Choose one.*

**36.** Six months after release, a spam filter misses twice as much spam, yet nobody has changed it. Which life-cycle activity should have caught this earlier?

- A. Model development
- B. Monitoring
- C. Data preparation
- D. Prompt engineering

*Choose one.*

**37.** A chatbot retrains each night on answers that users mark as helpful. A group marks harmful answers as helpful. What control fits best?

- A. Retrain every hour so that bad feedback is quickly replaced by good.
- B. Hide the helpful button from users who write long messages.
- C. Review and filter the feedback before it is used in training.
- D. Raise the context window so that more feedback fits.

*Choose one.*

**38.** An AI system recommends freezing customer accounts. The bank requires an officer to approve each freeze before it happens. What is this design called?

- A. Unsupervised learning
- B. Human-in-the-loop
- C. Federated learning
- D. Zero-shot decision

*Choose one.*

**39.** An AI blocks bad traffic by itself, thousands of times a day. A manager watches a dashboard and can pause it at any time. Which principle does the manager's role show?

- A. Human oversight
- B. Human-in-the-loop approval of each action
- C. Human labelling of training data
- D. Human verification of data lineage

*Choose one.*

**40.** Analysts approve 400 AI verdicts an hour, and almost none are rejected. Why is this a weak form of human validation?

- A. Their approvals are logged with a time and name.
- B. They can't check the evidence at that speed.
- C. The AI should be approving the analysts' work.
- D. A low rejection rate proves the model is wrong.

*Choose one.*
