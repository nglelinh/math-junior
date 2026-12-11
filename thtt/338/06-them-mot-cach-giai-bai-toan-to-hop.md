---
layout: thtt_article
title: "Thêm một cách giải bài toán tổ hợp"
slug: "06-them-mot-cach-giai-bai-toan-to-hop"
section: "Chuẩn bị thi vào Đại học"
author: "Trần Mạnh Hưng (GV trường CĐSP TP Hồ Chí Minh)"
issue: 338
month: "08"
year: 2005
magazine_pages: "8"
pages: "8"
lang: vi
permalink: /thtt/338/06-them-mot-cach-giai-bai-toan-to-hop/
---

Đề thi tuyển sinh Đại học 2005, môn Toán khối A, câu IV phần 2 có bài toán về tổ hợp sau:

*Tìm số nguyên dương $n$ sao cho*

$$C_{2n+1}^1 - 2\cdot 2C_{2n+1}^2 + 3\cdot 2^2 C_{2n+1}^3 - 4\cdot 2^3 C_{2n+1}^4 + \dots + (2n + 1)\cdot 2^{2n} C_{2n+1}^{2n+1} = 2005.$$

Trong đáp án của Bộ GD&ĐT và lời giải trên THTT số 337 (7.2005) đã giải dựa vào việc lấy đạo hàm của đa thức dạng $(x + 1)^n$. Dưới đây trình bày thêm một cách giải chỉ dùng kiến thức của giải tích tổ hợp:

Ta có $(i + 1)C_{k+1}^{i+1} = (k + 1)C_k^i$, trong đó $i, k$ là các số nguyên, không âm. Từ đó:

$$C_{2n+1}^1 - 2\cdot 2C_{2n+1}^2 + 3\cdot 2^2 C_{2n+1}^3 - 4\cdot 2^3 C_{2n+1}^4 + \dots + (2n + 1)2^{2n}C_{2n+1}^{2n+1}$$

$$= (2n + 1)C_{2n}^0 - (2n + 1)\cdot 2C_{2n}^1 + (2n + 1)2^2 C_{2n}^2 - (2n + 1)2^3 C_{2n}^3 + \dots + (2n + 1)2^{2n}C_{2n}^{2n}$$

$$= (2n + 1)\left(C_{2n}^0 - 2C_{2n}^1 + 2^2 C_{2n}^2 - 2^3 C_{2n}^3 + \dots + 2^{2n}C_{2n}^{2n}\right) = (2n + 1)(1 - 2)^{2n} = 2n + 1.$$

Theo giả thiết ta có $2n + 1 = 2005 \Rightarrow n = 1002$.
