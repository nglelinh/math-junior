---
layout: thtt_article
title: "Tiếng Anh qua các bài toán — Bài số 7 & Bài dịch số 4"
slug: 16-tieng-anh-qua-cac-bai-toan-bai-so-7
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lân (Trường ĐHKHTN, ĐHQG Hà Nội), Hồ Hải (Hà Nội)"
issue: 466
month: "04"
year: 2016
magazine_pages: "38"
pages: [40]
lang: vi
permalink: /thtt/466/16-tieng-anh-qua-cac-bai-toan-bai-so-7/
---

## Bài số 7

**Problem.** *Given a rectangle paper of size $15\text{ cm} \times 20\text{ cm}$, fold it along a diagonal. Determine the area of the common part of two halves of the paper? (Question 12, HOMC 2014 exam).*

*Remark.* HOMC: Hanoi Open Mathematics Competition.

**Solution.** We need to compute the area of the triangle $BFD$. Using the fact that $AB = ED$, it is easy to see that two triangles $ABF$ and $EDF$ are equal (asa). Therefore, the triangle $FBD$ is isosceles with the base $BD$. Let $FG$ be the altitude of $FBD$. In the right triangle $FGD$, we have $GD = \dfrac{BD}{2} = \dfrac{25}{2}$ and $\cos(D_2) = \dfrac{AD}{BD} = \dfrac{20}{25} = \dfrac{4}{5}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/466/figures/hinh-16-bai7-gap-giay.svg' | relative_url }}" alt="Hình vẽ Bài số 7 — Gấp tờ giấy chữ nhật 15 cm × 20 cm theo đường chéo">
</figure>

Hence $FD = \dfrac{GD}{\cos(D_2)} = \dfrac{25}{2} \cdot \dfrac{5}{4} = \dfrac{125}{8}$. Thus the area of the triangle $BFD$ is $\dfrac{1}{2} \cdot AB \cdot FD = \dfrac{1875}{16}$.

### Từ vựng

| Tiếng Anh | Nghĩa tiếng Việt |
| :--- | :--- |
| *rectangle* | hình chữ nhật |
| *fold* | gấp |
| *diagonal* | đường chéo |
| *area* | diện tích |
| *triangle* | tam giác |
| *right triangle* | tam giác vuông |
| *angle-side-angle (asa)* | góc-cạnh-góc (g-c-g) |
| *isosceles* | tam giác cân (tính từ) |
| *altitude* | đường cao |

*Nguyễn Phú Hoàng Lân (Trường ĐHKHTN, ĐHQG Hà Nội)*

## Bài dịch số 4

**Bài toán.** *Chứng minh rằng dãy số $\{A_n\}$ ($n = 1, 2, 3, \dots$), trong đó $A_n = 1 + \dfrac{1}{2} + \dots + \dfrac{1}{n}$ tiến tới dương vô cùng.*

**Lời giải.** Xét dãy con $\{A_{2^m}\}$ ($m = 1, 2, 3, \dots$), ta có

$$A_2 = 1 + \frac{1}{2},\qquad A_4 = 1 + \frac{1}{2} + \left(\frac{1}{3} + \frac{1}{4}\right) > 1 + \frac{1}{2} + \left(\frac{1}{4} + \frac{1}{4}\right) = 1 + \frac{2}{2},$$

$$A_8 = 1 + \frac{1}{2} + \left(\frac{1}{3} + \frac{1}{4}\right) + \left(\frac{1}{5} + \frac{1}{6} + \frac{1}{7} + \frac{1}{8}\right) > 1 + \frac{1}{2} + \left(\frac{1}{4} + \frac{1}{4}\right) + \left(\frac{1}{8} + \frac{1}{8} + \frac{1}{8} + \frac{1}{8}\right) = 1 + \frac{3}{2}, \dots$$

Bằng cách nhóm các số hạng theo cách trên, dễ thấy rằng $A_{2^m} > 1 + \dfrac{m}{2}$. Vì thế dãy con $\{A_{2^m}\}$ tiến tới dương vô cùng. Nhưng dãy số đã cho là dãy dương tăng dần, nên dãy này cũng tiến tới dương vô cùng.

*Lưu ý.* Ý tưởng phép chứng minh trên là của Nicole Oresme (người Pháp, khoảng 1323 - 1382).

*Nhận xét.* Các bạn ở Hà Nội, Yên Bái, Hưng Yên, Nghệ An, Vĩnh Long đã gửi lời dịch chính xác sớm về Tòa soạn.

*Hồ Hải (Hà Nội)*
