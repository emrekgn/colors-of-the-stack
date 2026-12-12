# About Colors of the Stack

Colors of the Stack explores the full spectrum of backend engineering, from database internals to cloud
infrastructure, one colourful layer at a time.

Every system is a stack of layers, and most of the interesting problems live where one layer meets the next. Each post
takes one layer, or one boundary between layers, and looks at how it actually works, why it was built that way, and
what it costs when it goes wrong.

## What you'll find here

- **Design patterns & deep dives:** how things work under the hood, from concurrency and the transactional outbox to
  database internals, and the patterns that hold up in production.
- **System design & architecture:** event-driven systems, microservices, and the trade-offs behind them.
- **Cloud & observability:** Kubernetes, Helm, and knowing what your system is doing, even when it runs somewhere
  with no internet connection.
- **AI infrastructure & streaming:** Kafka, real-time video pipelines, and serving models on GPUs without letting the
  bill grow with them.

## Why the logo is a flame graph

A flame graph is the profiler's picture of a call stack: each row is one layer of calls, and the widest towers are
where the time goes. The logo is one of these, drawn in colour, one colour per layer.

## About me

I'm Emre Akkaya, a Staff Software Engineer with more than 13 years of building backend systems.

I started as a full-stack Java developer on enterprise and open-source projects, and spent over seven years leading
teams as a tech lead and engineering manager. Today I work on real-time video AI infrastructure for healthcare.

Along the way I have:

- built Kafka-centric, event-driven systems that handle millions of events per second;
- built real-time video pipelines with GStreamer, NVIDIA DeepStream and Triton Inference Server, taking RTSP and
  WebRTC camera feeds;
- designed an observability stack (Grafana, Prometheus, Loki, Alloy) that works offline and monitors hundreds of
  hospital rooms;
- run Java/Spring Boot and Python services on Kubernetes, and kept them running.

I hold an MSc in Computer Engineering. My thesis applied deep learning to named entity recognition on noisy Turkish
social media text. I maintain a few small open-source projects, including a Python client for Spring Cloud Config, and
I'm currently learning Rust.

## Disclaimer

Colors of the Stack is a personal publication. Everything here (posts, notes, code and diagrams) is my own ideas,
opinions and work.

- None of it represents the views or positions of my current or past employers, their clients or partners, or any
  project I am or have been involved in, open source included. None of it is endorsed by them.
- When I write about systems I've worked on, I describe them in general terms and leave out anything confidential or
  proprietary. Examples are simplified or made up.
- Code and advice are shared as-is, with no warranty. Test them before you rely on them in production.
- I'll get things wrong sometimes. If you spot a mistake, tell me in the comments and I'll correct it.

## Say hello

Subscribe to get new posts by email, or find me on [LinkedIn](https://www.linkedin.com/in/emre-kagan-akkaya) and
[GitHub](https://github.com/emrekgn).
