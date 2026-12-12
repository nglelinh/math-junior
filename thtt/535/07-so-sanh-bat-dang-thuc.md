---
layout: thtt_article
title: "So sánh bất đẳng thức"
slug: "07-so-sanh-bat-dang-thuc"
section: "Phương pháp giải toán"
author: "Nguyễn Tuấn Anh (GV THPT chuyên Nguyễn Quang Diêu, Đồng Tháp)"
issue: 535
month: 1
year: 2022
magazine_pages: "31–34"
pages: "31–34"
lang: vi
permalink: /thtt/535/07-so-sanh-bat-dang-thuc/
---

*Giới thiệu.* Trong bài viết sẽ điểm qua $20$ bất đẳng thức (BĐT) và sự liên kết giữa chúng. Ta quy ước cách viết sau: Với BĐT $(I)$ và $(J)$, ta viết:
$$(I) \Rightarrow (J)$$
nếu có một đánh giá trực tiếp để từ BĐT $(I)$ đúng, ta thu được BĐT $(J)$ cũng đúng.

*Với $a, b, c$ là các số thực dương* (đa số các BĐT đúng với trường hợp các biến không âm; tuy nhiên để tránh phức tạp trong lập luận không cần thiết, người viết đã thay đổi điều kiện là các biến đều dương). Khi đó ta có các BĐT sau:

- **BĐT 1 (Cauchy):** $\dfrac{a^3 + b^3 + c^3}{3} \ge abc.\qquad (I_1)$
- **BĐT 2:** $a^2 + b^2 + c^2 \ge ab + bc + ca.\qquad (I_2)$
- **BĐT 3:** $9(a + b)(b + c)(c + a) \ge 8(a + b + c)(ab + bc + ca).\qquad (I_3)$
- **BĐT 4:** $9(a^3 + b^3 + c^3) \ge (a + b + c)^3.\qquad (I_4)$
- **BĐT 5:** $\dfrac{a}{b} + \dfrac{b}{c} + \dfrac{c}{a} \ge 3.\qquad (I_5)$
- **BĐT 6:** $(a + b + c)\left(\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}\right) \ge 9.\qquad (I_6)$
- **BĐT 7 (Nesbitt):** $\dfrac{a}{b + c} + \dfrac{b}{c + a} + \dfrac{c}{a + b} \ge \dfrac{3}{2}.\qquad (I_7)$
- **BĐT 8:** $\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} \ge \dfrac{9}{a + b + c}.\qquad (I_8)$
- **BĐT 9:** $\dfrac{2}{a + b} + \dfrac{2}{b + c} + \dfrac{2}{c + a} \ge \dfrac{9}{a + b + c}.\qquad (I_9)$
- **BĐT 10:** $\dfrac{(a^2 + b^2 + c^2)(a + b + c)^2}{(ab + bc + ca)^2} \ge 3.\qquad (I_{10})$
- **BĐT 11:** $3(a^3 + b^3 + c^3) \ge (a^2 + b^2 + c^2)(a + b + c).\qquad (I_{11})$
- **BĐT 12:** $\dfrac{bc}{b + c} + \dfrac{ca}{c + a} + \dfrac{ab}{a + b} \le \dfrac{1}{2}(a + b + c).\qquad (I_{12})$
- **BĐT 13 (Schur):** $a^3 + b^3 + c^3 + 3abc \ge ab(a + b) + bc(b + c) + ca(c + a).\qquad (I_{13})$
- **BĐT 14:** $\dfrac{3}{4}\cdot\sqrt[3]{\dfrac{a^3 + b^3 + c^3}{3}} + \dfrac{1}{4}\cdot\dfrac{a + b + c}{3} \ge \sqrt{\dfrac{a^2 + b^2 + c^2}{3}}.\qquad (I_{14})$
- **BĐT 15:** $27(a^3 + b^3 + c^3)^2 \ge (bc + ca + ab)(a + b + c)^4.\qquad (I_{15})$
- **BĐT 16 (IMO 1984):** $\dfrac{7}{27}(a + b + c)^3 + 2abc \ge (ab + bc + ca)(a + b + c).\qquad (I_{16})$
- **BĐT 17 (Jack Garfunkel):** $\dfrac{a^2 + b^2 + c^2}{ab + bc + ca} + \dfrac{8abc}{(a + b)(b + c)(c + a)} \ge 2.\qquad (I_{17})$
- **BĐT 18 (Russia năm 2000):** Với $a, b, c > 0$ thỏa mãn $abc = 1$. Chứng minh rằng: $a^2 + b^2 + c^2 + a + b + c \ge 2(ab + bc + ca).\qquad (I_{18})$
- **BĐT 19 (Hong Kong năm 1997):** $\dfrac{3 + \sqrt{3}}{9} \ge \dfrac{abc\left(a + b + c + \sqrt{a^2 + b^2 + c^2}\right)}{(a^2 + b^2 + c^2)(ab + bc + ca)}.\qquad (I_{19})$
- **BĐT 20 (Việt Nam TST 2021):** Với $a, b, c$ là các số thực không âm thỏa mãn: $2(a^2 + b^2 + c^2) + 3(ab + bc + ca) = 5(a + b + c)$. Khi đó: $4(a^2 + b^2 + c^2) + 2(ab + bc + ca) + 7abc \le 25.\qquad (I_{20})$

## Các đánh giá liên kết trực tiếp

Ta có các đánh giá sau:

- **$(I_1) \Leftrightarrow (I_2)$:**
$$a^2 + b^2 + c^2 = (ab + bc + ca) + \frac{3}{a + b + c}\left(\frac{a^3 + b^3 + c^3}{3} - abc\right).$$

- **$(I_1) \Rightarrow (I_3)$:**
$$9(a + b)(b + c)(c + a) \ge 8(a + b + c)(ab + bc + ca) + \frac{243}{16}\frac{(ab + bc + ca)^2}{(a + b + c)^4}\left(\frac{a^3 + b^3 + c^3}{3} - abc\right).$$

- **$(I_3) \Rightarrow (I_1)$:**
$$\frac{a^3 + b^3 + c^3}{3} - abc \ge \frac{1}{3}[9(a + b)(b + c)(c + a) - 8(a + b + c)(ab + bc + ca)].$$

- **$(I_1) \Rightarrow (I_4)$:**
$$9(a^3 + b^3 + c^3) \ge (a + b + c)^3 + 15\left(\frac{a^3 + b^3 + c^3}{3} - abc\right).$$

- **$(I_4) \Rightarrow (I_1)$:**
$$\frac{a^3 + b^3 + c^3}{3} \ge abc + \frac{1}{24}[9(a^3 + b^3 + c^3) - (a + b + c)^3].$$

- **$(I_1) \Rightarrow (I_5)$:**
$$\frac{a}{b} + \frac{b}{c} + \frac{c}{a} \ge 3 + \frac{9}{(a + b + c)^3}\left(\frac{a^3 + b^3 + c^3}{3} - abc\right).$$

- **$(I_5) \Rightarrow (I_1)$:**
$$\frac{a^3 + b^3 + c^3}{3} \ge abc + \frac{27abc(ab + bc + ca)^2}{4(a + b + c)^4}\left(\frac{a}{b} + \frac{b}{c} + \frac{c}{a} - 3\right).$$

- **$(I_1) \Rightarrow (I_6)$:**
$$(a + b + c)\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right) \ge 9 + \frac{48}{(a + b + c)^3}\left(\frac{a^3 + b^3 + c^3}{3} - abc\right).$$

- **$(I_6) \Rightarrow (I_1)$:**
$$\frac{a^3 + b^3 + c^3}{3} \ge abc + \frac{1}{3}abc\left[(a + b + c)\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right) - 9\right].$$

- **$(I_1) \Rightarrow (I_7)$:**
$$\frac{a}{b + c} + \frac{b}{c + a} + \frac{c}{a + b} \ge \frac{3}{2} + \frac{6}{(a + b + c)^3}\left(\frac{a^3 + b^3 + c^3}{3} - abc\right).$$

- **$(I_7) \Rightarrow (I_1)$:**
$$\frac{a^3 + b^3 + c^3}{3} \ge abc + \frac{1}{96}(59 + 11\sqrt{33})\frac{(ab + bc + ca)^2}{a + b + c}\left(\frac{a}{b + c} + \frac{b}{c + a} + \frac{c}{a + b} - \frac{3}{2}\right).$$

- **$(I_1) \Rightarrow (I_8)$:**
$$\frac{1}{a} + \frac{1}{b} + \frac{1}{c} \ge \frac{9}{a + b + c} + \frac{48}{(a + b + c)^4}\left(\frac{a^3 + b^3 + c^3}{3} - abc\right).$$

- **$(I_8) \Rightarrow (I_1)$:**
$$\frac{a^3 + b^3 + c^3}{3} \ge abc + \frac{1}{3}abc(a + b + c)\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c} - \frac{9}{a + b + c}\right).$$

- **$(I_1) \Rightarrow (I_9)$:**
$$\frac{2}{a + b} + \frac{2}{b + c} + \frac{2}{c + a} \ge \frac{9}{a + b + c} + \frac{6(\sqrt{3} - 1)}{(a^2 + b^2 + c^2)(a + b + c)^2}\left(\frac{a^3 + b^3 + c^3}{3} - abc\right).$$

- **$(I_9) \Rightarrow (I_1)$:**
$$\frac{a^3 + b^3 + c^3}{3} \ge abc + \frac{1}{192}(59 + 11\sqrt{33})(ab + bc + ca)^2\left(\frac{2}{a + b} + \frac{2}{b + c} + \frac{2}{c + a} - \frac{9}{a + b + c}\right).$$

- **$(I_1) \Rightarrow (I_{10})$:**
$$\frac{(a^2 + b^2 + c^2)(a + b + c)^2}{(ab + bc + ca)^2} \ge 3 + \frac{36}{(a + b + c)^3}\left(\frac{a^3 + b^3 + c^3}{3} - abc\right).$$

- **$(I_{10}) \Rightarrow (I_1)$:**
$$\frac{a^3 + b^3 + c^3}{3} \ge abc + \frac{(ab + bc + ca)^2}{4(a + b + c)}\left[\frac{(a^2 + b^2 + c^2)(a + b + c)^2}{(ab + bc + ca)^2} - 3\right].$$

- **$(I_1) \Rightarrow (I_{11})$:**
$$3(a^3 + b^3 + c^3) \ge (a^2 + b^2 + c^2)(a + b + c) + 3\left(\frac{a^3 + b^3 + c^3}{3} - abc\right).$$

- **$(I_{11}) \Rightarrow (I_1)$:**
$$\frac{a^3 + b^3 + c^3}{3} \ge abc + \frac{1}{6}[3(a^3 + b^3 + c^3) - (a^2 + b^2 + c^2)(a + b + c)].$$

- **$(I_1) \Rightarrow (I_{12})$:**
$$\frac{1}{2}(a + b + c) \ge \frac{bc}{b + c} + \frac{ca}{c + a} + \frac{ab}{a + b} + \frac{3}{2(a + b + c)^2}\left(\frac{a^3 + b^3 + c^3}{3} - abc\right).$$

- **$(I_{12}) \Rightarrow (I_1)$:**
$$\frac{a^3 + b^3 + c^3}{3} \ge abc - \frac{1}{3}(a + b + c)^2\left[\frac{1}{2}(a + b + c) - \left(\frac{bc}{b + c} + \frac{ca}{c + a} + \frac{ab}{a + b}\right)\right].$$

- **$(I_1) \Rightarrow (I_{13})$:**
$$a^3 + b^3 + c^3 + 3abc \ge ab(a + b) + bc(b + c) + ca(c + a) + \frac{1}{3}\left(\frac{a^3 + b^3 + c^3}{3} - abc\right)M^2$$
với $M = \dfrac{6(a^2 + b^2 + c^2)}{(a + b + c)^2} - 3$.

- **$(I_{13}) \Rightarrow (I_1)$:**
$$\frac{a^3 + b^3 + c^3}{3} \ge abc + \frac{1}{3}\left\{a^3 + b^3 + c^3 + 3abc - [ab(a + b) + bc(b + c) + ca(c + a)]\right\}.$$

- **$(I_1) \Rightarrow (I_{14})$:**
$$\frac{3}{4}\cdot\sqrt[3]{\frac{a^3 + b^3 + c^3}{3}} + \frac{1}{4}\cdot\frac{a + b + c}{3} \ge \sqrt{\frac{a^2 + b^2 + c^2}{3}} + \frac{1 + \frac{3}{2}\sqrt[3]{18} - 2\sqrt{6}}{(a + b + c)^2}\left(\frac{a^3 + b^3 + c^3}{3} - abc\right).$$

- **$(I_{14}) \Rightarrow (I_1)$:**
$$\frac{a^3 + b^3 + c^3}{3} \ge abc + \frac{17(a + b + c)^2}{9}\left(\frac{3}{4}\cdot\sqrt[3]{\frac{a^3 + b^3 + c^3}{3}} + \frac{1}{4}\cdot\frac{a + b + c}{3} - \sqrt{\frac{a^2 + b^2 + c^2}{3}}\right).$$

- **$(I_1) \Rightarrow (I_{15})$:**
$$27(a^3 + b^3 + c^3)^2 \ge (bc + ca + ab)(a + b + c)^4 + 12(a + b + c)^3\left(\frac{a^3 + b^3 + c^3}{3} - abc\right).$$

- **$(I_{15}) \Rightarrow (I_1)$:**
$$\frac{a^3 + b^3 + c^3}{3} \ge abc + \frac{1}{81(a + b + c)^3}\left[27(a^3 + b^3 + c^3)^2 - (bc + ca + ab)(a + b + c)^4\right].$$

- **$(I_1) \Rightarrow (I_{16})$:**
$$\frac{7}{27}(a + b + c)^3 + 2abc \ge (ab + bc + ca)(a + b + c) + \frac{1}{9}\left(\frac{a^3 + b^3 + c^3}{3} - abc\right).$$

- **$(I_{16}) \Rightarrow (I_1)$:**
$$\frac{a^3 + b^3 + c^3}{3} \ge abc + \frac{9}{7}\left[\frac{7}{27}(a + b + c)^3 + 2abc - (ab + bc + ca)(a + b + c)\right].$$

- **$(I_1) \Rightarrow (I_{17})$:**
$$\frac{a^2 + b^2 + c^2}{ab + bc + ca} + \frac{8abc}{(a + b)(b + c)(c + a)} \ge 2 + \frac{1}{(a + b + c)^3}\left(\frac{a^3 + b^3 + c^3}{3} - abc\right)M^2$$
với $M = \dfrac{6(a^2 + b^2 + c^2)}{(a + b + c)^2} - 3$.

- **$(I_{17}) \Rightarrow (I_1)$:**
$$\frac{a^3 + b^3 + c^3}{3} \ge abc + \frac{2(ab + bc + ca)^2}{a + b + c}\left[\frac{a^2 + b^2 + c^2}{ab + bc + ca} + \frac{8abc}{(a + b)(b + c)(c + a)} - 2\right].$$

- **$(I_1) \Rightarrow (I_{18})$:**
$$a^2 + b^2 + c^2 + (a + b + c)\sqrt[3]{abc} \ge 2(ab + bc + ca) + \frac{1}{3(a + b + c)}\left(\frac{a^3 + b^3 + c^3}{3} - abc\right)M^2$$
với $M = \dfrac{6(a^2 + b^2 + c^2)}{(a + b + c)^2} - 3$.

- **$(I_{18}) \Rightarrow (I_1)$:**
$$\frac{a^3 + b^3 + c^3}{3} \ge abc + \frac{3}{10}(a + b + c)\left[a^2 + b^2 + c^2 + (a + b + c)\sqrt[3]{abc} - 2(ab + bc + ca)\right].$$

- **$(I_1) \Rightarrow (I_{19})$:**
$$\frac{3 + \sqrt{3}}{9} \ge \frac{abc\left(a + b + c + \sqrt{a^2 + b^2 + c^2}\right)}{(a^2 + b^2 + c^2)(ab + bc + ca)} + \frac{3 + \sqrt{3}}{3}\frac{1}{(a + b + c)^3}\left(\frac{a^3 + b^3 + c^3}{3} - abc\right).$$

- **$(I_{19}) \Rightarrow (I_1)$:**
$$\frac{a^3 + b^3 + c^3}{3} \ge abc + \frac{3 - \sqrt{3}}{8}\left[\frac{3 + \sqrt{3}}{9} - \frac{abc\left(a + b + c + \sqrt{a^2 + b^2 + c^2}\right)}{(a^2 + b^2 + c^2)(ab + bc + ca)}\right](a + b + c)^3.$$

- **$(I_1) \Rightarrow (I_{20})$:**
$$N^2 \ge 4(a^2 + b^2 + c^2) + 2(ab + bc + ca) + \frac{35abc}{N} + \frac{35(ab + bc + ca)^2}{(a + b + c)^5}\left(\frac{a^3 + b^3 + c^3}{3} - abc\right)$$
với $N = \dfrac{2(a^2 + b^2 + c^2) + 3(ab + bc + ca)}{a + b + c}$.

- **$(I_{20}) \Rightarrow (I_1)$:**
$$\frac{a^3 + b^3 + c^3}{3} - abc \ge \frac{4(a + b + c)}{27}\left\{N^2 - \left[4(a^2 + b^2 + c^2) + 2(ab + bc + ca) + \frac{35abc}{N}\right]\right\}$$
với $N = \dfrac{2(a^2 + b^2 + c^2) + 3(ab + bc + ca)}{a + b + c}$.

**Chứng minh.** Chứng minh các đánh giá trên trước hết ta chuẩn hóa $a + b + c = 3$. Khi đó tồn tại $t \in [0; 1)$ sao cho $ab + bc + ca = 3 - 3t^2$. Sử dụng kết quả quen thuộc sau:
$$(1 + t)^2(1 - 2t) \le abc \le (1 - t)^2(1 + 2t).$$

Thay vào các đánh giá, vấn đề còn lại đơn giản là biến đổi đại số hoặc có thể kết hợp khảo sát hàm số. Phần này xin dành cho bạn đọc.

Từ đó ta được:
$$(I_i) \Rightarrow (I_j) \quad \text{và} \quad (I_j) \Rightarrow (I_i),\quad \forall i \ne j.$$
