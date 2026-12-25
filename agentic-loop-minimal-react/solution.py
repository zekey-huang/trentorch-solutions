def run_react_loop(
    steps: list[tuple[str, str, str]],
    observations: dict[tuple[str, str], str],
    max_steps: int,
) -> list[tuple[str, str, str, str]]:
    """
    steps: the model's scripted (thought, action, action_input) turns, in
    order, as if already generated -- no real model call here.
    observations: (action, action_input) -> the tool's observation text
    for that exact call, simulating tool execution.
    max_steps: hard cap on how many steps the loop may take.

    Process steps in order, up to max_steps. For each step, look up its
    observation (or "NO_OBSERVATION_FOUND" if this exact call was never
    scripted) and append (thought, action, action_input, observation) to
    the trace. Stop immediately -- without a tool lookup -- the moment
    action == "finish", recording that final step with an empty
    observation.

    Returns the trace built so far.
    """
    trace = []
    max_steps = min(max_steps, len(steps))

    for i in range(max_steps):
        thought, action, action_input = steps[i][0], steps[i][1], steps[i][2]
        obs_text = ""
        if action == "finish":
            trace.append((thought, action, action_input, obs_text))
            return trace
        # process look up its observarion 
        if (action, action_input) in observations:
            obs_text = observations[(action, action_input)]
        else:
            obs_text = "NO_OBSERVATION_FOUND"

        trace.append((thought, action, action_input, obs_text))

    return trace
