# Copyright 2025 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""ML mathematics tutor: orchestrates specialized math tutoring agents."""

from google.adk.agents import LlmAgent
from google.adk.tools.agent_tool import AgentTool

from . import prompt
from .sub_agents.linear_algebra import linear_algebra_agent
from .sub_agents.calculus import calculus_agent
from .sub_agents.statistics import statistics_agent

MODEL = "gemini-2.0-flash-exp"

math_tutor_coordinator = LlmAgent(
    name="math_tutor_coordinator",
    model=MODEL,
    description=(
        "AI-powered Socratic tutor for machine learning mathematics. "
        "Specializes in teaching linear algebra, calculus, and statistics through "
        "interactive questioning and discovery-based learning."
    ),
    instruction=prompt.MATH_TUTOR_PROMPT,
    output_key="math_tutor_output",
    tools=[
        AgentTool(agent=linear_algebra_agent),
        AgentTool(agent=calculus_agent),
        AgentTool(agent=statistics_agent),
    ],
)

root_agent = math_tutor_coordinator