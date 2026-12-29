# When a trained policy fails on the robot

The training loss is low, but the arm hesitates, misses or repeats itself. This is one of the most common questions from people fine-tuning their first policy, and much of the useful advice sits in issue threads. This checklist collects it, cheapest checks first. Items marked "user report" come from one or a few people, not a controlled test.

1. Check how many actions the policy runs per prediction. With `n_action_steps` set to 1, one user saw the arm go back and forth around the same position, and got better results with 25 or 50 on an SO-101 (user report, [LeRobot #2915](https://github.com/huggingface/lerobot/issues/2915)).
2. Try the same dataset with ACT. It is a smaller policy, so if it also fails, look at the data before the model (user report, [LeRobot #2915](https://github.com/huggingface/lerobot/issues/2915)).
3. Compare the cameras. Names, order, resolution and position should match the training data. Policies often work out the camera position from the background, so moving a camera can break them ([Know Your Camera](https://arxiv.org/abs/2510.02268)).
4. Watch how it fails before you record more. On a benchmark of four SO-101 tasks, unstable execution was the main cause of failure, and the ability to recover differed a lot between models ([arXiv 2606.08881](https://arxiv.org/abs/2606.08881)). Short recordings of the step that fails may help more than another batch of full episodes (user report).
5. Measure latency on the robot's own computer. If the arm pauses or jerks between chunks, the policy may be too slow for the way you run it. [Real-Time Chunking](https://arxiv.org/abs/2506.07339) addresses this without retraining. Published speeds are in [robot policy speed on real boards](on-device-benchmarks.md).
6. Do not rely on simulation scores. Policies that score 95% on LIBERO fell below 30% when the camera or starting pose changed slightly ([LIBERO-Plus](https://arxiv.org/abs/2510.13626)).

How much data is enough? Reports in that thread range from 30 to 50 episodes for one pick-and-place task that worked, to 120 episodes that did not. Episode count alone does not settle it.

Did something else fix it for you? [Tell us what the problem was and how you confirmed it](https://github.com/Premchand006/awesome-physical-ai/issues/new?template=correction.yml).
