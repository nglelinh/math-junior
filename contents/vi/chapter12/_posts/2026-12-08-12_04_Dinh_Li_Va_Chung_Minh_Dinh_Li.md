---
layout: post
title: "Định lí và chứng minh định lí"
chapter: '12'
order: 4
lang: vi
categories:
- chapter12
lesson_type: required
excerpt: "Cấu trúc giả thiết - kết luận của một định lí và cách viết bài chứng minh hình học chặt chẽ đầu tiên."
---

Đo hàng trăm cái bàn hay hàng nghìn góc bằng thước đo độ rồi thấy chúng bằng nhau chỉ là **quan sát thực nghiệm** — không thể đo hết vô hạn trường hợp. Để khẳng định một tính chất luôn đúng mãi mãi với mọi hình vẽ, toán học dùng **định lí** và **chứng minh**.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- phân biệt **tiên đề** (thừa nhận không chứng minh) và **định lí** (khẳng định suy ra bằng lập luận);
- tách được **giả thiết (GT)** và **kết luận (KL)** của một định lí dạng "Nếu ... thì ...";
- trình bày một bài chứng minh ngắn gọn theo từng bước nhân – quả logic.

</div>

## Định lí, giả thiết và kết luận

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Định lí).** **Định lí** là một khẳng định được suy ra từ những khẳng định được coi là đúng (tiên đề hoặc các định lí đã biết).

Một định lí thường phát biểu dưới dạng *"Nếu $A$ thì $B$"*:
- Phần sau chữ *"Nếu"* (điều đã cho) là **giả thiết (GT)**.
- Phần sau chữ *"thì"* (điều phải suy ra) là **kết luận (KL)**.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Xét định lí: *"Nếu một đường thẳng cắt hai đường thẳng song song thì hai góc đồng vị bằng nhau."*
- **GT:** Đường thẳng $c$ cắt $a, b$ và $a \parallel b$.
- **KL:** Hai góc đồng vị bằng nhau.
</div>

## Cách viết một chứng minh hình học

**Chứng minh định lí** là dùng lập luận suy diễn: bắt đầu từ giả thiết, kết hợp các định nghĩa, tiên đề và định lí đã biết để dẫn từng bước tới kết luận. Mỗi bước đều nên ghi rõ lí do (ví dụ: *kề bù*, *đối đỉnh*, *theo GT*).

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Hai góc cùng phụ hoặc cùng bù).** Nếu hai góc cùng bù với một góc thứ ba thì hai góc đó bằng nhau.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.**
- **GT:** $\widehat{A} + \widehat{C} = 180^\circ$ và $\widehat{B} + \widehat{C} = 180^\circ$.
- **KL:** $\widehat{A} = \widehat{B}$.

Từ giả thiết ta có $\widehat{A} = 180^\circ - \widehat{C}$ và $\widehat{B} = 180^\circ - \widehat{C}$. Suy ra $\widehat{A} = \widehat{B}$.
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Ghi giả thiết và kết luận của định lí: *"Hai góc đối đỉnh thì bằng nhau."*

<details>
<summary>Đáp án</summary>

- **GT:** Hai góc $\widehat{O_1}$ và $\widehat{O_2}$ đối đỉnh.
- **KL:** $\widehat{O_1} = \widehat{O_2}$.

</details>

**Bài tập 2 (Thông hiểu).** Hãy chứng minh định lí: *"Hai tia phân giác của hai góc kề bù tạo thành một góc vuông."*

<details>
<summary>Đáp án</summary>

- **GT:** $\widehat{xOy}$ và $\widehat{yOx'}$ kề bù; $Om, On$ lần lượt là tia phân giác của $\widehat{xOy}$ và $\widehat{yOx'}$.
- **KL:** $\widehat{mOn} = 90^\circ$.
- **Chứng minh:** Vì $Om, On$ là tia phân giác nên $\widehat{mOy} = \dfrac{1}{2}\widehat{xOy}$ và $\widehat{yOn} = \dfrac{1}{2}\widehat{yOx'}$.
  Vì $Oy$ nằm giữa $Om$ và $On$ nên $\widehat{mOn} = \widehat{mOy} + \widehat{yOn} = \dfrac{1}{2}(\widehat{xOy} + \widehat{yOx'}) = \dfrac{1}{2} \cdot 180^\circ = 90^\circ$.

</details>

**Bài tập 3 (Vận dụng).** Chứng minh rằng: *"Nếu hai đường thẳng phân biệt cùng song song với một đường thẳng thứ ba thì chúng song song với nhau."* (Gợi ý: kẻ một đường thẳng $d$ cắt cả ba đường thẳng.)

<details>
<summary>Đáp án</summary>

- **GT:** $a \parallel c$, $b \parallel c$ ($a, b$ phân biệt).
- **KL:** $a \parallel b$.
- **Chứng minh:** Kẻ đường thẳng $d$ cắt $c$ (nên cũng cắt $a$ và $b$, vì nếu $d \parallel a$ thì trái với Tiên đề Euclid). Gọi các góc đồng vị tạo bởi $d$ với $a, b, c$ lần lượt là $\widehat{A_1}, \widehat{B_1}, \widehat{C_1}$.
  Vì $a \parallel c \implies \widehat{A_1} = \widehat{C_1}$; vì $b \parallel c \implies \widehat{B_1} = \widehat{C_1}$.
  Suy ra $\widehat{A_1} = \widehat{B_1}$. Vì đây là cặp góc đồng vị bằng nhau nên $a \parallel b$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Mọi định lí đều có dạng $GT \implies KL$ và cần được chứng minh bằng suy luận chặt chẽ.
- Khi trình bày chứng minh, mỗi bước suy ra phải nêu rõ căn cứ (theo GT, kề bù, đối đỉnh, so le trong,...).
</div>
