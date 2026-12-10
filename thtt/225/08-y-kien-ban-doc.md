---
layout: thtt_article
title: "Ý kiến bạn đọc (về bài toán tìm GTNN trong THTT số 202)"
slug: "08-y-kien-ban-doc"
section: "Ý kiến bạn đọc"
author: "Nhóm học sinh 10A Trường PTTH Nguyễn Trãi, quận Ba Đình – Hà Nội"
issue: 225
month: 3
year: 1996
magazine_pages: "Bìa 3"
lang: vi
permalink: /thtt/225/08-y-kien-ban-doc/
---

Trong bài «Hình học hóa nội dung và cách giải một số bài toán Đại số», Tạp chí THTT 202 tháng 4/94, có bài tập: *Tìm giá trị nhỏ nhất của hàm số $y = \sqrt{x^2 - x + 1} + \sqrt{x^2 - \sqrt{3}x + 1}$*. Tác giả cho đáp số $y = 2$? **Kết quả này sai!**

Thật vậy: Với $x = \sqrt{3} - 1$ (miền xác định của hàm số) thì $y = \sqrt{2 - \sqrt{3}}(\sqrt{3} + 1) < 2$ (chứng minh dễ dàng). Cho nên $y = 2$ không phải là giá trị nhỏ nhất của hàm số. Cũng theo phương pháp hình học, cách giải bài này như sau:

$$y = \sqrt{\left(x - \frac{1}{2}\right)^2 + \left(0 - \frac{\sqrt{3}}{2}\right)^2} + \sqrt{\left(x - \frac{\sqrt{3}}{2}\right)^2 + \left(0 - \frac{1}{2}\right)^2}. \tag{1}$$

Gọi $M(x; 0)$, $A\left(\dfrac{1}{2}; \dfrac{\sqrt{3}}{2}\right)$, $B\left(\dfrac{\sqrt{3}}{2}; \dfrac{1}{2}\right)$ thì việc tìm giá trị nhỏ nhất của hàm số (1) tương đương với bài toán: *Tìm khoảng cách ngắn nhất $d = MA + MB$*. Ở đây $A, B$ cố định, $M$ chạy trên trục hoành $Ox$.

- Lấy $B'\left(\dfrac{\sqrt{3}}{2}; -\dfrac{1}{2}\right)$ đối xứng $B\left(\dfrac{\sqrt{3}}{2}; \dfrac{1}{2}\right)$ qua trục hoành.
- Nối $AB'$ cắt $Ox$ ở $M$ cần tìm. Phương trình đường thẳng $AB'$ là:

$$y = -\frac{1}{2} + \frac{\sqrt{3} + 1}{1 - \sqrt{3}}\left(x - \frac{\sqrt{3}}{2}\right).$$

$AB'$ cắt $Ox$ tại $M$, $M$ có tung độ $y = 0$ nên $x = \sqrt{3} - 1$. Khi đó giá trị nhỏ nhất của hàm số (1) là $y = (\sqrt{3} + 1)\sqrt{2 - \sqrt{3}}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/225/figures/fig-08-h1.svg' | relative_url }}" alt="Hình vẽ Ý kiến bạn đọc: Phép đối xứng qua trục Ox tìm điểm M để MA + MB nhỏ nhất">
  <figcaption>Hình vẽ minh họa phương pháp hình học</figcaption>
</figure>

*Nhóm học sinh 10A Trường PTTH Nguyễn Trãi, quận Ba Đình – Hà Nội*
