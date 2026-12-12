---
layout: thtt_article
title: "Tiếng Anh qua các bài toán — Bài số 1"
slug: "05-tieng-anh-qua-cac-bai-toan-bai-so-1"
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phụ Hoàng Lân"
issue: 460
month: "10"
year: 2015
magazine_pages: "9"
pages: "9"
lang: vi
permalink: /thtt/460/05-tieng-anh-qua-cac-bai-toan-bai-so-1/
---

*LTS. Bắt đầu từ số 460 này, Tòa soạn Tạp chí TH&amp;TT khôi phục lại chuyên mục Tiếng Anh qua các bài toán nhằm giúp các bạn học sinh nắm thêm các từ vựng Tiếng Anh, qua đó có thể đọc hiểu các cuốn sách, các bài viết trên Tạp chí phổ thông trên thế giới về môn Toán. Tòa soạn nêu tên và tặng Tạp chí cho các bạn có bản dịch tốt và sẽ tổng kết khen thưởng vào cuối năm học.*

**Problem.** Let $A = \{1, 2, \dots, n\}$ and let $P(A)$ be the set of all subsets of $A$. How many elements does $P(A)$ have?

**Solution.** Let $S$ be the set of all bit strings of length $n$. We construct an one-to-one correspondence between $P(A)$ and $S$ as follows. For each $B = \{i_1, \dots, i_s\} \in P(A)$ where $1 \le i_1 < \dots < i_s \le n$, we assign $B$ to the string $b_1b_2\dots b_n$ in which $b_i = 1$ if and only if $i \in B$. For example, in the case $n = 4$, $\emptyset \leftrightarrow 0000$, $\{1, 2, 4\} \leftrightarrow 1101,\dots$ It is not difficult to check that this map is actually a bijection from $P(A)$ to $S$. Therefore the number of elements in $P(A)$ is equal to the number of bit strings of length $n$ which is $2^n$.

### TỪ VỰNG

| Tiếng Anh | Nghĩa tiếng Việt |
|---|---|
| set | tập hợp |
| subset | tập con |
| elements | phần tử |
| bit | một đơn vị thông tin cơ bản gồm $2$ giá trị $1$ hoặc $0$ (đúng, sai) |
| string | băng, dải |
| length | độ dài |
| construct | xây dựng (động từ) |
| one-to-one correspondence | song ánh (danh từ) |
| as follows | như sau |
| assign | ấn định |
| check | kiểm tra (động từ) |
| bijection | song ánh (danh từ) |

*NGUYỄN PHỤ HOÀNG LÂN (Trường ĐHKHTN, ĐHQG Hà Nội)*
