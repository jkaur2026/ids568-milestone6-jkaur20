# Agent Report

Overview
In this assignment, I built a simple agent system that decides how to respond to user queries related to exercise. The agent uses two main tools: a retrieval function to get relevant information and a summarization function powered by a language model. It also has the ability to directly answer questions without retrieval depending on the query.

How the Agent Works
The agent first takes in a user query and checks for keywords like "what" or "why". If those keywords are present, the agent decides to use the retrieval tool to fetch related information. After retrieving the information, it then sends it to the summarization tool to generate a final answer.

If the query does not contain those keywords, the agent skips retrieval and directly generates an answer using the model.

#Tools Used
The tool seletion is based on simple keyword matching
The Queries that contained "what" or "why" used retrieval and summarization while the other queries used direct answer
- get_info: simulates retrieving relevant information based on the query  
- summarize_text: summarizes the retrieved information using the Mistral model  

## Observations
From running the 10 queries, I noticed that:
- Most queries triggered the retrieval + summarization flow  
- Some queries used the direct answer path  
- The agent decision logic worked as expected based on the query structure  
- The outputs were generally relevant to the exercise topic  

## Limitations
- The retrieval tool is very basic and does not actually search a real database  
- The decision logic is simple and only checks for keywords  
- Some responses can take longer due to model generation time  

## Conclusion
Overall, the agent successfully demonstrates a simple decision-making pipeline. It can choose between retrieving information and directly answering queries, which shows the basic idea of how intelligent agents can operate. Even though the system is simple, it effectively handles different types of user queries and produces reasonable responses.