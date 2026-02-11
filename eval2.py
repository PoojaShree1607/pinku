# import openai
# from sentence_transformers import SentenceTransformer
# from sklearn.metrics.pairwise import cosine_similarity

# # Semantic similarity model
# model = SentenceTransformer('all-MiniLM-L6-v2')

# # Your QA list and chatbot responses dict (keep as you have)
# qa_list = [
#     {
#         "question": "for A8 where i have to maintain unit tpt files?",
#         "answer": "unit tpt should be maintained under FID_A8\\test\\unit"
#     },
#     {
#         "question": "what is the key features of A008_BCLIB_R22b_TL221_R004 toolchain for A8",
#         "answer": "Minor updates and bugfixes\nChanged Signal conditioning C-Functions name\nUpdated Diagnostic Routine blocks\nNew TPT patch for multi core execution issues."
#     },
#     {
#         "question": "What are the different patterns for load load spectra for one load?",
#         "answer": "Pattern 1 –For One X-Class (Example From THC System)\nPattern 1 –For One X-Class (Example From DLS SMC System)\nPattern 2 –For More than one X-Class (Example From THC System)\nPattern 2 –For More than one X-Class (Example From DLS SMC System)"
#     },
#     {
#         "question": "what is 'Window Size init' in safety parameter of E2E and its rule",
#         "answer": "rule: tFD/CycleTime of Signal\nmeaning: Size of the monitoring window for the state machine during state INIT"
#     },
#     {
#         "question": "steps for inmap creation (Patterns for bus assignment) and what is the recommended name for inmap?",
#         "answer": "Open the DD using dsddman. In DD context menu Create Bus Struct Block in Model option is available under Daimler AR Toolchain, which can create a Bus structure for selected component (Ex: ……i\\Components) blocks..\nThe recommended name for InMap subsystem is In_map/InMap."
#     },
#     {
#         "question": "how nsync is calculated for receiving signals",
#         "answer": "nSync = DataUpdatePeriod/SampleTimeSWC"
#     },
#     {
#         "question": "NCD release date for R16 MB.EA-M",
#         "answer": "17.07.2025"
#     },
#     {
#         "question": "VI Tag for GitLab",
#         "answer": "If a pure VI delivery is desired, the following tag can be used:\n<BRId>_<FId>_NCD<YY>-<CW><a,b,c>_VI_(<1...n>?)\nFor example: 580_HRN_NCD25-05b_VI_1"
#     },
#     {
#         "question": "how to change stack size in PIL board",
#         "answer": "Stack size is initially set to 16k. As some models have a larger demand, stack size needs to be adjusted, e.g. to 48k. Definition is in …\\ApplicationBuilder\\BoardPackages\\TBTC397\\Task62\\tc397.lsl"
#     },
#     {
#         "question": "how to debug in SIL simulation?",
#         "answer": "Debugging a TPT SIL\n\nUsing Microsoft Visual Studio\nMake sure Code is generated for the model already (at least one SIL test has been executed)\nDisable Code Generation at testing (set TPT Environment variable 'codegen_active = 0')\nOpen Model and open the TargetLink main Dialog. Proceed with the following steps (See Image below)\nEnable Debugging Checkbox (under 'Simulation tab/Host Simulation')\nPress Apply to activate the Settings\nGo to the 'Code Generation' tab and press the arrow next to 'Build SIL', here select 'Compile SIL' (does not generate new Code, only the Simulation Frame and should be quick).\nWait until done and go back to the Simulation tab again. Now select 'Start Debugger'.\nVisual Studio will now open. Please select the <FID>_<AID> Option in the Just-In-Time Debugger\nWait until connected. Add a breakpoint on the desired place in the Code and start the test case from TPT (or a normal SIL-Simulation)\nAt start/end of a TPT Simulation and at other occasions (for instance opening GUIs), an exception in Visual studios will be thrown. Just press 'Continue' here and the Simulation will proceeded."
#     },
#     {
#         "question": "what the Matlab R2024b installation key",
#         "answer": "R2024b File Installation Key: 23940-61208-01428-40342-61649"
#     },
#     {
#         "question": "what is latest released toolchain version of A8 IDE.",
#         "answer": "A008_BCLIB_R22b_TL221_R004"
#     },
#     {
#         "question": "summarize the standup meeting points for Apr 18, 2025",
#         "answer": "Described A8 R004 toolchain details, refer following page to know more details. modelers who interested to volunteer for joining Pilot CH migration, kindly align with your respective CL and notify Toolchain team.\nA8 - v3 B&C - Body & Comfort - Collaboration - Confluence\nAs discussed, requesting all Toolchain users to reach following MS Teams channel for Toolchain related queries or support (***Requesting everyone to avoid individual pings to Toolchain team on Toolchain related queries or support).\nDWT_BCLIB_Toolchain | Query | Microsoft Teams"
#     },
#     {
#         "question": "what are basic Guideline for PIL Testcase design",
#         "answer": "Maximum number of lines that needs to be covered in a single sample time\nHint: To check intermediate outputs in TPT using displayable to validate the triggering of functions.\nCover all the functionality in the model.\nLooping functionality maximum iteration and all 'loops' covered.\nLookup table calculation (Interpolation).\nIn case of 'if-else' chose the loop with maximum number of code - Main/Complex functionality like division operation\nActivate IO control, Routines and Functional request from Server.\nFunctionalities like NVRAM, Timeout and Debounce, Signal Conditioning blocks and DTCs.\nPossibility of parallel execution of all the subsystem at any level in model.\nTimers and Counters, Turn on and Turn off delay.\nAll inputs should be processed in case of Array inputs.\nAssesslet should be designed to check the final output value for the functionality\nRecommendation: A maximum of 5 test cases needs to be created newly (under PIL_Stress_test folder) for PIL testing\nTest cases should Design test cases with as small as possible time span as test cases running on PIL will be real time (Time limit for test case execution). Try to avoid empty run. Like after init, try to start functions without any wait or blank run."
#     },
#     {
#         "question": "what are the meaning of each bits in Diagnostic fault Code status of DTC.",
#         "answer": "bit bitmask state\ndescription\n7 0x80 warning Indicator Requested Server is requesting warning Indicator to be active\n6 0x40 Test Not Completed This Operation Cycle DTC test not completed this operation cycle"
#     }]


# chatbot_responses_dict = {
#     "for A8 where i have to maintain unit tpt files?": 
#         "I do not have enough information regarding where to maintain unit TPT files for A8. If you can provide more context or specify your question further, I would be happy to help!",
        
#     "what is the key features of A008_BCLIB_R22b_TL221_R004 toolchain for A8":
#         "The key features of the A008_BCLIB_R22b_TL221_R004 toolchain for A8 include:\n\n"
#         "Minor Updates and Bugfixes: Various minor updates and bug fixes have been implemented to enhance the toolchain's functionality.\n\n"
#         "Changed Signal Conditioning C-Functions Name: The names of signal conditioning C-functions have been modified to improve clarity or consistency.\n\n"
#         "Updated Diagnostic Routine Blocks: Enhancements have been made to the diagnostic routine blocks for better performance.\n\n"
#         "New TPT Patch: A new patch has been introduced for TPT to address multi-core execution issues.\n\n"
#         "Effort Estimation: The effort required to implement this toolchain is estimated to be low, indicating that no major changes are expected.\n\n"
#         "If you need further details or have any additional questions, feel free to ask!",
        
#     "What are the different patterns for load load spectra for one load?":
#         "The document outlines two patterns for load spectra for one load:\n\n"
#         "Pattern 1 – For One X-Class: This pattern is recommended when there is only one class to store the count/frequency for load distribution analysis.\n\n"
#         "Pattern 2 – For More than one X-Class: This pattern is used when there are multiple classes involved in the load spectra.\n\n"
#         "If you would like more details on either of these patterns or need further clarification, please let me know!",
        
#     "what is \"Window Size init\" in safety parameter of E2E and its rule":
#         "\"Window Size init\" in the safety parameters refers to the size of the monitoring window for the state machine during the state INIT. The rule associated with it is defined as follows:\n\n"
#         "Window Size init: The size is calculated based on the formula tFD/CycleTime of Signal.\n"
#         "If you need further clarification or additional details, feel free to ask!",
        
#     "steps for inmap creation (Patterns for bus assignment) and what is the recommended name for inmap?":
#         "The steps for InMap creation in the context of bus assignment are as follows:\n\n"
#         "Open the DD using dsddman.\n"
#         "In the DD context menu, select the option Create Bus Struct Block in Model under the Daimler AR Toolchain to create a Bus structure for the selected component (e.g., ……i\\Components blocks).\n"
#         "Once the callback is executed, a CreateBusDef block will be created in a new model along with a message.\n"
#         "Copy the CreateBusDef block and paste it into the InMap block section. The current window Create_BusDef can be closed without saving.\n"
#         "Rename the CreateBusDef block according to the FID and ensure that the signal names are set accordingly.\n"
#         "The Bus Assignment block can then be used to assign the signal values.\n"
#         "The recommended name for the InMap subsystem is In_map/InMap.\n\n"
#         "If you need more details or have further questions, please let me know!",
        
#     "how nsync is calculated for receving signals":
#         "The document does not provide specific information on how nsync is calculated for receiving signals. If you have a particular aspect of nsync or receiving signals that you would like to know more about, please provide additional details, and I will do my best to assist you!",
        
#     "NCD release date for R16 MB.EA-M":
#         "The NCD release date for R16 MB.EA-M is scheduled for 22.08. If you need more information or further assistance, please let me know!",
        
#     "VI Tag for GitLab":
#         "The document does not provide specific information on the VI Tag for GitLab. If you have any additional context or specific questions regarding VI Tags, please share, and I will do my best to assist you!",
        
#     "how to change stack size in PIL board":
#         "To change the stack size in the PIL board, follow these steps:\n\n"
#         "Locate the code snippet in the file …\\ApplicationBuilder\\BoardPackages\\TBTC397\\Task62\\tc397.lsl where the stack size is defined.\n"
#         "Identify the following line:\n"
#         "#define USTACK_TC0 16k /* user stack size tc0 */\n"
#         "Change it to your desired stack size, for example:\n"
#         "#define USTACK_TC0 48k /* user stack size tc0 */\n"
#         "This adjustment will set the user stack size to 48k.\n\n"
#         "If you need further clarification or assistance with another aspect, please let me know!",
        
#     "how to debug in SIL simulation?":
#         "To debug in SIL (Software-in-the-Loop) simulation, follow these steps:\n\n"
#         "Prepare the Model: Ensure that the model is code generatable in the CGen variant.\n\n"
#         "Set Environment Variables in TPT:\n"
#         "- Set codegen_active = 1\n"
#         "- Set code_coverage_active = 0\n"
#         "- Set tl_plots_on = 1\n\n"
#         "Connect Sinks: Connect sinks in the model for the variables you need to debug.\n\n"
#         "Run the Test Case in TPT: Make sure code generation occurs through TPT after the settings are applied.\n\n"
#         "Using Microsoft Visual Studio:\n"
#         "- Make sure code is generated for the model (at least one SIL test executed).\n"
#         "- Disable code generation at testing by setting codegen_active = 0 in TPT.\n"
#         "- Open the model and the TargetLink main dialog.\n"
#         "- Enable the Debugging checkbox under the \"Simulation\" tab/Host Simulation.\n"
#         "- Apply the settings.\n"
#         "- Go to the \"Code Generation\" tab and select \"Compile SIL\" (this does not generate new code).\n"
#         "- Once done, go back to the Simulation tab and select \"Start Debugger\".\n"
#         "- Visual Studio will open; select the appropriate option in the Just-In-Time Debugger.\n"
#         "- Wait until connected, add breakpoints in the code, and start the test case from TPT or run a normal SIL simulation.\n"
#         "- If exceptions occur in Visual Studio during simulation, press 'Continue' to proceed.\n\n"
#         "For more information, refer to the dSPACE Help documentation on debugging in SIL simulation mode.\n\n"
#         "If you have further questions or need additional clarification, feel free to ask!",
        
#     "what the Matlab R2024b installation key":
#         "The installation key for MATLAB R2024b is:\n\n"
#         "23940-61208-01428-40342-61649\n\n"
#         "If you need further assistance or additional information, please let me know!",
        
#     "what is latest released toolchain version of A8 IDE.":
#         "The latest released toolchain version of A8 IDE is A008_BCLIB_R22b_TL221_R004. If you need more information or assistance, feel free to ask!",
        
#     "summarize the standup meeting points for Apr 18, 2025":
#         "I do not have enough information regarding the standup meeting points for April 18, 2025. If you can provide more context or details, I would be happy to assist you further!",
        
#     "what are basic Guideline for PIL Testcase design":
#         "The basic guidelines for PIL (Processor-in-the-Loop) test case design include:\n\n"
#         "Clear Test Objectives: Define specific goals for what the test aims to achieve.\n\n"
#         "Realistic Scenarios: Design test cases that reflect real-world conditions and use cases.\n\n"
#         "Parameter Variation: Systematically vary input parameters to ensure comprehensive coverage.\n\n"
#         "Error Handling: Include test cases that assess the system's response to invalid or unexpected inputs.\n\n"
#         "Documentation: Clearly document each test case, including inputs, expected outputs, and assumptions.\n\n"
#         "Reusability: Create test cases that can be reused for different configurations or versions.\n\n"
#         "Automated Testing: Where feasible, automate test cases to facilitate repeat testing and integration.\n\n"
#         "If you need further details or specific examples, feel free to ask!",
        
#     "what are the meaning of each bits in Diagnostic fault Code status of DTC.":
#         "The document does not provide specific information on the meaning of each bit in the Diagnostic Fault Code status of DTC. If you have more context or specific questions regarding Diagnostic Fault Codes, please share, and I will do my best to assist you!"
# }
# def semantic_similarity(reference, response):
#     ref_emb = model.encode(reference).reshape(1, -1)
#     resp_emb = model.encode(response).reshape(1, -1)
#     return float(cosine_similarity(ref_emb, resp_emb)[0][0])

# def correctness(reference, response):
#     return int(reference.strip() == response.strip())

# def evaluate_all():
#     results = []
#     for qa in qa_list:
#         question = qa["question"]
#         reference = qa["answer"]
#         response = chatbot_responses_dict.get(question, "")

#         corr = correctness(reference, response)
#         sem_sim = semantic_similarity(reference, response)

#         results.append({
#             "question": question,
#             "reference_answer": reference,
#             "chatbot_response": response,
#             "correctness": corr,
#             "semantic_similarity": sem_sim
#         })

#     return results

# # if __name__ == "__main__":
# #     evaluation_results = evaluate_all()
# #     for res in evaluation_results:
# #         print(f"Question: {res['question']}")
# #         print(f"Reference Answer: {res['reference_answer']}")
# #         print(f"Chatbot Response: {res['chatbot_response']}")
# #         print(f"Correctness: {res['correctness']}")
# #         print(f"Semantic Similarity: {res['semantic_similarity']:.4f}")
# #         print("-" * 40)
# import streamlit as st

# def show_evaluation_dashboard(evaluation_results):
#     st.title("Chatbot Evaluation Results")

#     if not evaluation_results:
#         st.warning("No evaluation results to display.")
#         return

#     # Show summary metrics
#     correctness_scores = [res['correctness'] for res in evaluation_results]
#     semantic_scores = [res['semantic_similarity'] for res in evaluation_results]

#     st.metric("Average Correctness", f"{sum(correctness_scores)/len(correctness_scores):.2f}")
#     st.metric("Average Semantic Similarity", f"{sum(semantic_scores)/len(semantic_scores):.2f}")

#     # Display detailed results in expandable sections
#     for i, res in enumerate(evaluation_results, 1):
#         with st.expander(f"Q{i}: {res['question']}"):
#             st.markdown(f"**Reference Answer:** {res['reference_answer']}")
#             st.markdown(f"**Chatbot Response:** {res['chatbot_response']}")
#             st.markdown(f"**Correctness:** {res['correctness']}")
#             st.markdown(f"**Semantic Similarity:** {res['semantic_similarity']:.4f}")

# if __name__ == "__main__":
#     evaluation_results = evaluate_all()  # Your existing function
    
#     import streamlit as st
#     show_evaluation_dashboard(evaluation_results)

import streamlit as st
import openai
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

# Semantic similarity model
model = SentenceTransformer('all-MiniLM-L6-v2')

# Your QA list and chatbot responses dict
qa_list = [
    {
        "question": "for A8 where i have to maintain unit tpt files?",
        "answer": "unit tpt should be maintained under FID_A8\\test\\unit"
    },
    {
        "question": "what is the key features of A008_BCLIB_R22b_TL221_R004 toolchain for A8",
        "answer": "Minor updates and bugfixes\nChanged Signal conditioning C-Functions name\nUpdated Diagnostic Routine blocks\nNew TPT patch for multi core execution issues."
    },
    {
        "question": "What are the different patterns for load load spectra for one load?",
        "answer": "Pattern 1 –For One X-Class (Example From THC System)\nPattern 1 –For One X-Class (Example From DLS SMC System)\nPattern 2 –For More than one X-Class (Example From THC System)\nPattern 2 –For More than one X-Class (Example From DLS SMC System)"
    },
    {
        "question": "what is 'Window Size init' in safety parameter of E2E and its rule",
        "answer": "rule: tFD/CycleTime of Signal\nmeaning: Size of the monitoring window for the state machine during state INIT"
    },
    {
        "question": "steps for inmap creation (Patterns for bus assignment) and what is the recommended name for inmap?",
        "answer": "Open the DD using dsddman. In DD context menu Create Bus Struct Block in Model option is available under Daimler AR Toolchain, which can create a Bus structure for selected component (Ex: ……i\\Components) blocks..\nThe recommended name for InMap subsystem is In_map/InMap."
    },
    {
        "question": "how nsync is calculated for receiving signals",
        "answer": "nSync = DataUpdatePeriod/SampleTimeSWC"
    },
    {
        "question": "NCD release date for R16 MB.EA-M",
        "answer": "17.07.2025"
    },
    {
        "question": "VI Tag for GitLab",
        "answer": "If a pure VI delivery is desired, the following tag can be used:\n<BRId>_<FId>_NCD<YY>-<CW><a,b,c>_VI_(<1...n>?)\nFor example: 580_HRN_NCD25-05b_VI_1"
    },
    {
        "question": "how to change stack size in PIL board",
        "answer": "Stack size is initially set to 16k. As some models have a larger demand, stack size needs to be adjusted, e.g. to 48k. Definition is in …\\ApplicationBuilder\\BoardPackages\\TBTC397\\Task62\\tc397.lsl"
    },
    {
        "question": "how to debug in SIL simulation?",
        "answer": "Debugging a TPT SIL\n\nUsing Microsoft Visual Studio\nMake sure Code is generated for the model already (at least one SIL test has been executed)\nDisable Code Generation at testing (set TPT Environment variable 'codegen_active = 0')\nOpen Model and open the TargetLink main Dialog. Proceed with the following steps (See Image below)\nEnable Debugging Checkbox (under 'Simulation tab/Host Simulation')\nPress Apply to activate the Settings\nGo to the 'Code Generation' tab and press the arrow next to 'Build SIL', here select 'Compile SIL' (does not generate new Code, only the Simulation Frame and should be quick).\nWait until done and go back to the Simulation tab again. Now select 'Start Debugger'.\nVisual Studio will now open. Please select the <FID>_<AID> Option in the Just-In-Time Debugger\nWait until connected. Add a breakpoint on the desired place in the Code and start the test case from TPT (or a normal SIL-Simulation)\nAt start/end of a TPT Simulation and at other occasions (for instance opening GUIs), an exception in Visual studios will be thrown. Just press 'Continue' here and the Simulation will proceeded."
    },
    {
        "question": "what the Matlab R2024b installation key",
        "answer": "R2024b File Installation Key: 23940-61208-01428-40342-61649"
    },
    {
        "question": "what is latest released toolchain version of A8 IDE.",
        "answer": "A008_BCLIB_R22b_TL221_R004"
    },
    {
        "question": "summarize the standup meeting points for Apr 18, 2025",
        "answer": "Described A8 R004 toolchain details, refer following page to know more details. modelers who interested to volunteer for joining Pilot CH migration, kindly align with your respective CL and notify Toolchain team.\nA8 - v3 B&C - Body & Comfort - Collaboration - Confluence\nAs discussed, requesting all Toolchain users to reach following MS Teams channel for Toolchain related queries or support (***Requesting everyone to avoid individual pings to Toolchain team on Toolchain related queries or support).\nDWT_BCLIB_Toolchain | Query | Microsoft Teams"
    },
    {
        "question": "what are basic Guideline for PIL Testcase design",
        "answer": "Maximum number of lines that needs to be covered in a single sample time\nHint: To check intermediate outputs in TPT using displayable to validate the triggering of functions.\nCover all the functionality in the model.\nLooping functionality maximum iteration and all 'loops' covered.\nLookup table calculation (Interpolation).\nIn case of 'if-else' chose the loop with maximum number of code - Main/Complex functionality like division operation\nActivate IO control, Routines and Functional request from Server.\nFunctionalities like NVRAM, Timeout and Debounce, Signal Conditioning blocks and DTCs.\nPossibility of parallel execution of all the subsystem at any level in model.\nTimers and Counters, Turn on and Turn off delay.\nAll inputs should be processed in case of Array inputs.\nAssesslet should be designed to check the final output value for the functionality\nRecommendation: A maximum of 5 test cases needs to be created newly (under PIL_Stress_test folder) for PIL testing\nTest cases should Design test cases with as small as possible time span as test cases running on PIL will be real time (Time limit for test case execution). Try to avoid empty run. Like after init, try to start functions without any wait or blank run."
    },
    {
        "question": "what are the meaning of each bits in Diagnostic fault Code status of DTC.",
        "answer": "bit bitmask state\ndescription\n7 0x80 warning Indicator Requested Server is requesting warning Indicator to be active\n6 0x40 Test Not Completed This Operation Cycle DTC test not completed this operation cycle"
    }]


chatbot_responses_dict = {
    "for A8 where i have to maintain unit tpt files?": 
        "I do not have enough information regarding where to maintain unit TPT files for A8. If you can provide more context or specify your question further, I would be happy to help!",
        
    "what is the key features of A008_BCLIB_R22b_TL221_R004 toolchain for A8":
        "The key features of the A008_BCLIB_R22b_TL221_R004 toolchain for A8 include:\n\n"
        "Minor Updates and Bugfixes: Various minor updates and bug fixes have been implemented to enhance the toolchain's functionality.\n\n"
        "Changed Signal Conditioning C-Functions Name: The names of signal conditioning C-functions have been modified to improve clarity or consistency.\n\n"
        "Updated Diagnostic Routine Blocks: Enhancements have been made to the diagnostic routine blocks for better performance.\n\n"
        "New TPT Patch: A new patch has been introduced for TPT to address multi-core execution issues.\n\n"
        "Effort Estimation: The effort required to implement this toolchain is estimated to be low, indicating that no major changes are expected.\n\n"
        "If you need further details or have any additional questions, feel free to ask!",
        
    "What are the different patterns for load load spectra for one load?":
        "The document outlines two patterns for load spectra for one load:\n\n"
        "Pattern 1 – For One X-Class: This pattern is recommended when there is only one class to store the count/frequency for load distribution analysis.\n\n"
        "Pattern 2 – For More than one X-Class: This pattern is used when there are multiple classes involved in the load spectra.\n\n"
        "If you would like more details on either of these patterns or need further clarification, please let me know!",
        
    "what is \"Window Size init\" in safety parameter of E2E and its rule":
        "\"Window Size init\" in the safety parameters refers to the size of the monitoring window for the state machine during the state INIT. The rule associated with it is defined as follows:\n\n"
        "Window Size init: The size is calculated based on the formula tFD/CycleTime of Signal.\n"
        "If you need further clarification or additional details, feel free to ask!",
        
    "steps for inmap creation (Patterns for bus assignment) and what is the recommended name for inmap?":
        "The steps for InMap creation in the context of bus assignment are as follows:\n\n"
        "Open the DD using dsddman.\n"
        "In the DD context menu, select the option Create Bus Struct Block in Model under the Daimler AR Toolchain to create a Bus structure for the selected component (e.g., ……i\\Components blocks).\n"
        "Once the callback is executed, a CreateBusDef block will be created in a new model along with a message.\n"
        "Copy the CreateBusDef block and paste it into the InMap block section. The current window Create_BusDef can be closed without saving.\n"
        "Rename the CreateBusDef block according to the FID and ensure that the signal names are set accordingly.\n"
        "The Bus Assignment block can then be used to assign the signal values.\n"
        "The recommended name for the InMap subsystem is In_map/InMap.\n\n"
        "If you need more details or have further questions, please let me know!",
        
    "how nsync is calculated for receving signals":
        "The document does not provide specific information on how nsync is calculated for receiving signals. If you have a particular aspect of nsync or receiving signals that you would like to know more about, please provide additional details, and I will do my best to assist you!",
        
    "NCD release date for R16 MB.EA-M":
        "The NCD release date for R16 MB.EA-M is scheduled for 22.08. If you need more information or further assistance, please let me know!",
        
    "VI Tag for GitLab":
        "The document does not provide specific information on the VI Tag for GitLab. If you have any additional context or specific questions regarding VI Tags, please share, and I will do my best to assist you!",
        
    "how to change stack size in PIL board":
        "To change the stack size in the PIL board, follow these steps:\n\n"
        "Locate the code snippet in the file …\\ApplicationBuilder\\BoardPackages\\TBTC397\\Task62\\tc397.lsl where the stack size is defined.\n"
        "Identify the following line:\n"
        "#define USTACK_TC0 16k /* user stack size tc0 */\n"
        "Change it to your desired stack size, for example:\n"
        "#define USTACK_TC0 48k /* user stack size tc0 */\n"
        "This adjustment will set the user stack size to 48k.\n\n"
        "If you need further clarification or assistance with another aspect, please let me know!",
        
    "how to debug in SIL simulation?":
        "To debug in SIL (Software-in-the-Loop) simulation, follow these steps:\n\n"
        "Prepare the Model: Ensure that the model is code generatable in the CGen variant.\n\n"
        "Set Environment Variables in TPT:\n"
        "- Set codegen_active = 1\n"
        "- Set code_coverage_active = 0\n"
        "- Set tl_plots_on = 1\n\n"
        "Connect Sinks: Connect sinks in the model for the variables you need to debug.\n\n"
        "Run the Test Case in TPT: Make sure code generation occurs through TPT after the settings are applied.\n\n"
        "Using Microsoft Visual Studio:\n"
        "- Make sure code is generated for the model (at least one SIL test executed).\n"
        "- Disable code generation at testing by setting codegen_active = 0 in TPT.\n"
        "- Open the model and the TargetLink main dialog.\n"
        "- Enable the Debugging checkbox under the \"Simulation\" tab/Host Simulation.\n"
        "- Apply the settings.\n"
        "- Go to the \"Code Generation\" tab and select \"Compile SIL\" (this does not generate new code).\n"
        "- Once done, go back to the Simulation tab and select \"Start Debugger\".\n"
        "- Visual Studio will open; select the appropriate option in the Just-In-Time Debugger.\n"
        "- Wait until connected, add breakpoints in the code, and start the test case from TPT or run a normal SIL simulation.\n"
        "- If exceptions occur in Visual Studio during simulation, press 'Continue' to proceed.\n\n"
        "For more information, refer to the dSPACE Help documentation on debugging in SIL simulation mode.\n\n"
        "If you have further questions or need additional clarification, feel free to ask!",
        
    "what the Matlab R2024b installation key":
        "The installation key for MATLAB R2024b is:\n\n"
        "23940-61208-01428-40342-61649\n\n"
        "If you need further assistance or additional information, please let me know!",
        
    "what is latest released toolchain version of A8 IDE.":
        "The latest released toolchain version of A8 IDE is A008_BCLIB_R22b_TL221_R004. If you need more information or assistance, feel free to ask!",
        
    "summarize the standup meeting points for Apr 18, 2025":
        "I do not have enough information regarding the standup meeting points for April 18, 2025. If you can provide more context or details, I would be happy to assist you further!",
        
    "what are basic Guideline for PIL Testcase design":
        "The basic guidelines for PIL (Processor-in-the-Loop) test case design include:\n\n"
        "Clear Test Objectives: Define specific goals for what the test aims to achieve.\n\n"
        "Realistic Scenarios: Design test cases that reflect real-world conditions and use cases.\n\n"
        "Parameter Variation: Systematically vary input parameters to ensure comprehensive coverage.\n\n"
        "Error Handling: Include test cases that assess the system's response to invalid or unexpected inputs.\n\n"
        "Documentation: Clearly document each test case, including inputs, expected outputs, and assumptions.\n\n"
        "Reusability: Create test cases that can be reused for different configurations or versions.\n\n"
        "Automated Testing: Where feasible, automate test cases to facilitate repeat testing and integration.\n\n"
        "If you need further details or specific examples, feel free to ask!",
        
    "what are the meaning of each bits in Diagnostic fault Code status of DTC.":
        "The document does not provide specific information on the meaning of each bit in the Diagnostic Fault Code status of DTC. If you have more context or specific questions regarding Diagnostic Fault Codes, please share, and I will do my best to assist you!"
}


def semantic_similarity(reference, response):
    ref_emb = model.encode(reference).reshape(1, -1)
    resp_emb = model.encode(response).reshape(1, -1)
    return float(cosine_similarity(ref_emb, resp_emb)[0][0])

def correctness(reference, response):
    return int(reference.strip() == response.strip())

def evaluate_all():
    results = []
    for qa in qa_list:
        question = qa["question"]
        reference = qa["answer"]
        response = chatbot_responses_dict.get(question, "")

        corr = correctness(reference, response)
        sem_sim = semantic_similarity(reference, response)

        results.append({
            "question": question,
            "reference_answer": reference,
            "chatbot_response": response,
            "correctness": corr,
            "semantic_similarity": sem_sim
        })

    return results

def show_evaluation_dashboard(evaluation_results):
    st.title("Chatbot Evaluation Results")

    if not evaluation_results:
        st.warning("No evaluation results to display.")
        return

    # Show summary metrics
    correctness_scores = [res['correctness'] for res in evaluation_results]
    semantic_scores = [res['semantic_similarity'] for res in evaluation_results]

    st.metric("Average Correctness", f"{sum(correctness_scores)/len(correctness_scores):.2f}")
    st.metric("Average Semantic Similarity", f"{sum(semantic_scores)/len(semantic_scores):.2f}")

    # Display detailed results in expandable sections
    for i, res in enumerate(evaluation_results, 1):
        with st.expander(f"Q{i}: {res['question']}"):
            st.markdown(f"**Reference Answer:** {res['reference_answer']}")
            st.markdown(f"**Chatbot Response:** {res['chatbot_response']}")
            st.markdown(f"**Correctness:** {res['correctness']}")
            st.markdown(f"**Semantic Similarity:** {res['semantic_similarity']:.4f}")

if __name__ == "__main__":
    evaluation_results = evaluate_all()
    show_evaluation_dashboard(evaluation_results)

