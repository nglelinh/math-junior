---
layout: thtt_article
title: "Sai lầm ở đâu? (Giải đáp kỳ 577 – Sai ở đâu nhỉ?)"
slug: "sai-lam-o-dau"
section: "Sai lầm ở đâu?"
author: "Kihivi – Nguyễn Thanh Giang"
issue: 581
month: 11
year: 2025
magazine_pages: "47"
pages: "47"
lang: vi
permalink: /thtt/581/sai-lam-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/581/photos/sec-sai-lam.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp: Kết quả đã đúng chưa? *(Đề đăng trên TH&TT số 577, tháng 7 năm 2025)*

**Phân tích sai lầm.** Kết quả Minh chọn chưa đúng. Bạn Minh đã không đặt điều kiện $$(4^a + m)(4^b + m) \ne 0$$ và do đó không kiểm tra điều kiện sau khi tìm được $$m = \pm 2$$.

**Lời giải đúng.** Điều kiện: $$4^a + m \ne 0$$ và $$4^b + m \ne 0$$ $$(*)$$. Ta có $$a + b = 1 \Leftrightarrow b = 1 - a$$. Khi đó:

$$\frac{4^a}{4^a + m} + \frac{4^b}{4^b + m} = 1 \Leftrightarrow \frac{4^a + m \cdot 4^a + 4 + m \cdot 4^{1-a}}{4 + m \cdot 4^a + m \cdot 4^{1-a} + m^2} = 1 \Leftrightarrow m^2 = 4 \Leftrightarrow m = \pm 2.$$

- Với $$m = 2$$, bài toán được thoả mãn.
- Với $$m = -2$$, phương trình $$\dfrac{4^a}{4^a - 2} + \dfrac{4^b}{4^b - 2} = 1$$ không được thoả mãn với $$a = b = \dfrac{1}{2}$$ (làm mẫu bằng $$0$$).

Kết quả đúng: Chọn C. — *Kihivi*

## Sai ở đâu nhỉ?

**Bài toán.** *Trong bài kiểm tra có câu hỏi trắc nghiệm: Từ các chữ số $$0, 1, 2$$ có thể thành lập được bao nhiêu số tự nhiên có $$9$$ chữ số là bội số của $$3$$ và bé hơn $$2 \cdot 10^8$$?*
- A. $$2961$$
- B. $$2187$$
- C. $$2916$$
- D. $$2178$$

**Bạn Huy chọn đáp án C và giải như sau:**

Xét các số thỏa mãn yêu cầu bài toán có dạng $$A = \overline{a_1a_2a_3a_4a_5a_6a_7a_8a_9}$$, trong đó các $$a_i \in \{0; 1; 2\}$$ và các $$a_i$$ không đồng thời bằng $$0$$.
- Vì $$A < 2 \cdot 10^8$$ nên $$a_1 \in \{0; 1\} \Rightarrow a_1$$ có $$2$$ cách chọn.
- Các chữ số từ $$a_2$$ đến $$a_8$$ mỗi số đều có $$3$$ cách chọn.
- Chữ số $$a_9$$ chỉ có $$1$$ cách chọn (vì nếu $$a_1 + \dots + a_8$$ chia cho $$3$$ dư $$0$$ thì chọn $$a_9 = 0$$, dư $$1$$ thì chọn $$a_9 = 2$$ và dư $$2$$ thì chọn $$a_9 = 1$$).
- Suy ra có tất cả là $$2 \cdot 3^7 = 4374$$ số.

Xét các số dạng $$\overline{0a_2a_3a_4a_5a_6a_7a_8a_9}$$: có $$2$$ cách chọn $$a_2 \in \{1; 2\}$$, các chữ số từ $$a_3$$ đến $$a_8$$ mỗi số có $$3$$ cách chọn, $$a_9$$ có $$1$$ cách chọn. Các số dạng này có $$2 \cdot 3^6 = 1458$$.

Do đó số các số lập được thỏa mãn yêu cầu bài toán là $$4374 - 1458 = 2916$$.

*Khi thu bài thầy giáo nhìn kết quả của Huy và bảo kết quả của Huy không đúng. Huy xem lời giải mà không phát hiện ra chỗ sai. Theo bạn lời giải của Huy sai ở đâu?* — *Nguyễn Thanh Giang (GV THPT chuyên Hưng Yên)*
