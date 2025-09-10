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

"""Calculus tutor subagent"""

from google.adk.agents import LlmAgent
from . import prompt

MODEL = "gemini-2.0-flash-exp"

calculus_agent = LlmAgent(
    name="CalculusAgent",
    model=MODEL,
    description=(
        "Socratic tutor specializing in calculus and optimization for machine learning. "
        "Covers derivatives, gradients, optimization methods, and backpropagation. "
        "Uses questioning approach and connects concepts to ML applications."
    ),
    instruction=prompt.CALCULUS_PROMPT,
    output_key="calculus_output",
)