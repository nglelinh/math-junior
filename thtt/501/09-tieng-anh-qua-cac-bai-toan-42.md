---
layout: thtt_article
title: "Tiếng Anh qua các bài toán — Bài số 42 & Bài dịch số 39"
slug: "09-tieng-anh-qua-cac-bai-toan-42"
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lan & Hồ Hải"
issue: 501
month: 3
year: 2019
magazine_pages: "28"
lang: vi
permalink: /thtt/501/09-tieng-anh-qua-cac-bai-toan-42/
---

### Bài số 42

**Problem.** Three identical cans of cola, $2$ identical cans of green tea and $2$ identical cans of orange juice are arranged in a row. Calculate the number of arrangements if the $3$ cans of cola are all next to each other and the $2$ cans of green tea are not next to each other.

**Solution.** Consider the model `_(CCC)_O_O_`, where $C$ is for cola; $T$ is for green tea; and $O$ is for orange juice. We have $4$ spaces `_` to place $2$ $T$'s. Hence the number of arrangements is $C_4^2$.

Notice that the order of $2$ $T$'s here is not important since they are identical.

But we have $3$ such above models (`(CCC)` can be left, center, or right). Therefore the number of required arrangements is $3 \times C_4^2 = 18$.

**Từ vựng:**
- *Identical*: đồng nhất, giống hệt nhau
- *Arrangement*: sự sắp xếp

*Translated by Nguyễn Phú Hoàng Lan (College of Science – Vietnam National University, Hanoi)*

---

### Bài dịch số 39

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/501/photos/sec-bai-dich-39.webp' | relative_url }}" alt="Chuyên mục Bài dịch số 39">
</figure>

**Bài toán.** Một thư viện có $4$ bản sao giống hệt nhau của cuốn sách $A$, $2$ bản sao giống hệt nhau của cuốn sách $B$ và $5$ bản sao giống hệt nhau của cuốn sách $C$. $11$ cuốn sách này được xếp trên một kệ sách ở thư viện. Tính số cách sắp xếp khác nhau sao cho tất cả cuốn sách $A$ đặt cạnh nhau và không có cuốn sách $B$ nào đặt cạnh nhau.

**Lời giải.** Có nhiều cách để giải bài toán này. Chúng ta sẽ trình bày lời giải bằng phương pháp chèn. Khi đặt $5$ cuốn sách $C$ cạnh nhau, ta còn $6$ vị trí để đặt $(AAAA)$: `_C_C_C_C_C_`. Khi đặt $(AAAA)$ chẳng hạn `_C_C_(AAAA)_C_C_C_` chúng ta có $7$ vị trí để đặt quyển sách $B$. Chọn một vị trí để đặt cuốn sách $B$ đầu tiên vào, ví dụ `_C_C_(AAAA)_CBC_C_`, cuốn sách $B$ thứ hai có $6$ vị trí để đặt. Vậy số cách sắp xếp thỏa mãn đề bài là $\dfrac{6 \cdot 7 \cdot 6}{2} = 126$. Ta cần phải chia cho $2$ bởi vì khi hoán vị các cuốn sách $B$, ta không tạo ra cách sắp xếp mới nào. $\square$

*Lưu ý.* Bài toán trên là một câu trong đề kiểm tra toán cấp độ A.

*Hồ Hải (Hà Nội)*
