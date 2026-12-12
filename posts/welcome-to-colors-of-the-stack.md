# Layer 0: Welcome to Colors of the Stack

*Backend engineering, one layer at a time. What's coming, and why.*

The first time you open a flame graph of a slow service, it looks like noise: a wall of coloured bars piled on top of
each other. Then someone shows you how to read it. Each row is one layer of the call stack. The wider the bar, the more
time is spent there. Somewhere in that wall stands one tall, wide tower, and that's where your problem lives.

Backend systems work the same way. A single request passes through a load balancer, a service, a framework, a
connection pool, a message broker, a database and a disk. Each layer is reasonable on its own. Most of the interesting
problems, and most of the expensive ones, live where one layer meets the next.

Colors of the Stack is about those layers. (It's also why the logo is a flame graph.)

## Why I'm writing this

I've spent more than 13 years building backend systems: Java services, Kafka pipelines, Kubernetes clusters, and lately
real-time video AI infrastructure. Most of what I know I learned the hard way, in production and in incident reviews.

This is where I'll write those lessons down: the explanations I wish someone had handed me earlier, and the trade-offs
that never make it into the documentation.

## What you'll find here

- **Design patterns & deep dives:** how things really work under the hood, and the patterns that survive production.
- **System design & architecture:** event-driven systems, microservices, and the trade-offs behind each decision.
- **Cloud & observability:** running things on Kubernetes, and knowing what they're doing once they're there.
- **AI infrastructure & streaming:** Kafka, real-time video pipelines, and serving models on GPUs without the bill
  growing with them.

## What's coming first

- **How to read a flame graph**, and what it tells you that your dashboards don't.
- **Big messages on Kafka:** the claim-check pattern, or why you send a reference instead of the payload.
- **The transactional outbox:** how to stop losing events between your database and your broker.
- **Observability without the internet:** running Grafana, Prometheus and Loki where the data can't leave the
  building.

## Who it's for

Backend engineers who want to know what's under the abstraction, people moving from application code into
infrastructure, and tech leads who have to make the trade-off calls and explain them.

## A quick note

Everything here is my personal take, not my employer's. The
[About page](https://colorsofthestack.substack.com/about) has the full disclaimer.

## Say hello

If this sounds like your kind of thing, subscribe. Then leave a comment or reply to this email, and tell me which layer
of your stack keeps you up at night. The best answers will shape what I write next.

See you in the next layer,
Emre
