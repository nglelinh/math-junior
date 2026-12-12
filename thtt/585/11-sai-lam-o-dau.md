---
layout: thtt_article
title: "Sai lầm ở đâu? (Giải đáp kỳ 581 – Đúng hay không?)"
slug: "sai-lam-o-dau"
section: "Sai lầm ở đâu?"
author: "Kihivi – Nguyễn Văn Xá"
issue: 585
month: 3
year: 2026
magazine_pages: "47"
pages: "47"
lang: vi
permalink: /thtt/585/sai-lam-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/585/photos/banner-sailam.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>
## Giải đáp: Sai ở đâu nhỉ? *(Đề đăng trên TH&TT số 581, tháng 11 năm 2025)*

**Phân tích sai lầm.** Lời giải chưa loại các số có chữ số $$a_2 = 0$$, tức số có dạng $$\overline{00a_3 a_4 a_5 a_6 a_7 a_8 a_9}$$ có trong $4374$ số. Các số dạng này có $$2 \cdot 3^5$$ số.

Tương tự với $$a_i = 0$$ ($$i = 3, 4, \dots, 7$$), và $$a_8 = 0$$ có $1$ số (các $$a_i$$ đồng thời bằng $0$). Số các số này là:

$$2(3^5 + 3^4 + 3^3 + 3^2 + 3^1 + 1) + 1 = 729.$$

Do đó kết quả đúng phải là $4374 - (1458 + 729) = 2187$.

**Cách giải đơn giản hơn:** $$a_1$$ không thể là $0$; $$a_1$$ cũng không thể là $2$ vì số tự nhiên nhỏ nhất có $9$ chữ số dạng đó là $$2 \cdot 10^8$$ không nhỏ hơn $$2 \cdot 10^8$$. Vậy chỉ có $1$ cách chọn $$a_1 = 1$$.

Các chữ số từ $$a_2$$ đến $$a_8$$ mỗi chữ số đều có $3$ cách chọn. Chữ số $$a_9$$ chỉ có $1$ cách chọn (nếu $$a_1 + \dots + a_8$$ chia $3$ dư $0$ chọn $$a_9 = 0$$; dư $1$ chọn $$a_9 = 2$$; dư $2$ chọn $$a_9 = 1$$). Suy ra có tất cả $3^7 = 2187$ số.

*Nhận xét:* Không có bạn nào phát hiện được sai lầm trong bài này. — **Kihivi**

---

## Đúng hay không?

**Đề bài.** *Cho tập $$A = \{1; 2; 3; 4; 5; \dots; 100\}$$. Chọn tùy ý một tập con gồm $3$ phần tử của $$A$$ sao cho tổng $3$ phần tử đó bằng $91$. Tính xác suất để chọn được tập con của $$A$$ gồm $3$ phần tử lập thành cấp số nhân có công bội là số nguyên dương.*

**Lời giải của bạn Giang.** Gọi $$M$$ là biến cố cần tính xác suất.

Ta thấy rằng phương trình $$a + b + c = 91$$ có $$C_{90}^2$$ nghiệm nguyên dương. Trong số các nghiệm nguyên dương $$(a; b; c)$$ đó, không có nghiệm nào thỏa mãn $$a = b = c$$.

Nếu $$\begin{cases} a = b \ne c \\ a + b + c = 91 \end{cases} \Rightarrow \begin{cases} a \ne c \\ 2a + c = 91 \end{cases}$$ thì có $45$ cách chọn $$a$$ (nguyên dương từ $1$ đến $45$) và mỗi cách chọn $$a$$ có duy nhất một cách chọn $$b, c$$. Tương tự có $45$ nghiệm thỏa mãn $$a \ne b = c$$ và $45$ nghiệm thỏa mãn $$b \ne a = c$$.

Từ đó số nghiệm nguyên dương $$(a; b; c)$$ của $$a + b + c = 91$$ sao cho $$a, b, c$$ đôi một phân biệt là $$C_{90}^2 - 45 \cdot 3$$. Vậy số phần tử không gian mẫu là $$\lvert \Omega \rvert = C_{90}^2 - 45 \cdot 3 = 3870$$.

Nếu ba số $$a, b, c$$ có tổng bằng $91$ và lập thành cấp số nhân có công bội $$q$$ nguyên dương thì:

$$a + aq + aq^2 = 91 \Rightarrow 1 + q + q^2 \in \text{Ư}(91) = \{1; 7; 13; 91\} \Rightarrow q \in \{2; 3; 9\}.$$

Từ đó tìm ra các tập con gồm $3$ phần tử của $$A$$ thỏa mãn là $$\{1; 9; 81\}$$, $$\{7; 21; 63\}$$, $$\{13; 26; 52\}$$. Có $3$ kết quả thuận lợi cho biến cố $$M$$, $$\lvert M \rvert = 3$$.

Vậy $$P(M) = \dfrac{\lvert M \rvert}{\lvert \Omega \rvert} = \dfrac{3}{3870} = \dfrac{1}{1290}$$.

*Các bạn có tìm ra kết quả như vậy không?* — **Nguyễn Văn Xá (GV THPT Yên Phong số 2, xã Yên Phong, Bắc Ninh)**
