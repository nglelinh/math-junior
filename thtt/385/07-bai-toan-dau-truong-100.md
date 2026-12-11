---
layout: thtt_article
title: "Bài toán Đấu trường 100"
slug: "07-bai-toan-dau-truong-100"
section: "Toán học & Đời sống"
author: "Trần Hoàng Sơn (HS THPT chuyên Nguyễn Trãi, Hải Dương)"
issue: 385
month: "07"
year: 2009
magazine_pages: "12–13"
pages: "12–13"
lang: vi
permalink: /thtt/385/07-bai-toan-dau-truong-100/
---

Tối thứ 6 hằng tuần, trên kênh VTV3 Đài truyền hình Việt Nam có một chương trình giải trí rất hấp dẫn, đó là chương trình *"Đấu trường 100"*. Luật chơi của chương trình này như sau:

Đầu tiên, có $1000$ điểm được chia đều cho $100$ khán giả trong trường quay. Người chơi chính và các khán giả trong trường quay sẽ phải trả lời các câu hỏi mà chương trình đưa ra. Sau câu hỏi đầu tiên sẽ có một số khán giả trả lời sai và người chơi chính sẽ nhận được tổng số điểm mà những người đó đang giữ. Sau đó $1000$ điểm sẽ lại chia đều cho những người chơi còn lại (trước khi chia thì số điểm của mỗi người chơi lại là $0$) và họ sẽ cùng người chơi chính trả lời câu hỏi số $2$, sau câu hỏi người chơi chính lại nhận được thêm số điểm của những người trả lời sai. Cứ như vậy trò chơi sẽ kết thúc khi người chơi chính trả lời sai hay dừng cuộc chơi hoặc anh ta loại hết được $100$ khán giả cùng chơi trong trường quay. Số điểm sau cùng người chơi chính sẽ được nhân với $10\,000$ đồng và nó sẽ tương đương với số tiền mà anh ta nhận được.

Trong quá trình chơi người chơi chính được ba lần sử dụng quyền giải thoát, nghĩa là người dẫn chương trình sẽ đọc đáp án câu hỏi nhưng người chơi chính sẽ mất một số điểm lần lượt bằng $25\%$, $50\%$, $75\%$ số điểm mà anh ta hiện có và anh ta sẽ không được nhận điểm từ những người cùng chơi trả lời sai câu hỏi đó. Ngoài quyền giải thoát, người chơi chính còn có quyền nhân đôi, tức là nếu dùng quyền này tại một câu hỏi nào đó thì anh ta sẽ nhận được một số điểm gấp đôi tổng điểm của những người trả lời sai câu hỏi đó. Quyền nhân đôi chỉ được dùng $1$ lần trong cuộc chơi. Khi loại được $80$ khán giả thì người chơi chính chắc chắn nhận được $2$ triệu đồng tiền thưởng của ban tổ chức.

Bài viết quan tâm đến số tiền lớn nhất mà người chơi chính có thể nhận được, tức là số điểm lớn nhất mà anh ta có thể nhận được là bao nhiêu. Ta có thể thấy ngay rằng để có số điểm lớn nhất thì người chơi chính không được sử dụng quyền giải thoát nào cả và sử dụng quyền nhân đôi vào câu hỏi cuối cùng (khi đó chắc chắn anh ta sẽ có $1000 \times 2 = 2000$ điểm ở câu này và tất nhiên anh ta cần loại hết $100$ người cùng chơi).

Giả sử rằng người chơi chính có số điểm lớn nhất sau $n$ câu hỏi và tại câu hỏi thứ $i$ anh ta loại được $k_i$ người cùng chơi ($i = 1, 2, \dots, n$). Khi đó ta có

$$k_1 + k_2 + \dots + k_n = 100.$$

Nhận xét rằng những câu mà không có ai trả lời sai thì không ảnh hưởng đến điểm số người chơi chính nhận được, vì vậy có thể giả sử $k_i \ge 1$, $\forall i = 1, 2, \dots, n$. Theo luật chơi thì:

- Sau câu hỏi thứ nhất, người chơi chính nhận được $\dfrac{1000 \cdot k_1}{100}$ điểm.
- Sau câu hỏi thứ hai, người chơi chính nhận được $\dfrac{1000 \cdot k_2}{100 - k_1}$ điểm.
- Sau câu hỏi thứ ba, người chơi chính nhận được $\dfrac{1000 \cdot k_3}{100 - k_1 - k_2}$ điểm.
- Cứ như vậy, sau câu hỏi thứ $i$ ($1 < i < n$) người chơi chính nhận được $\dfrac{1000 \cdot k_i}{100 - \sum_{m=1}^{i-1} k_m}$ điểm.
- Tại câu hỏi thứ $n$ người chơi chính nhận được $2000$ điểm (vì người chơi sử dụng quyền nhân đôi ở câu hỏi thứ $n$ để được số điểm lớn nhất).

Vậy ta cần tìm giá trị lớn nhất của biểu thức

$$P(k_1, k_2, \dots, k_n) = 10k_1 + \sum_{i=2}^{n-1} \frac{1000 k_i}{100 - \sum_{m=1}^{i-1} k_m} + 2000. \qquad (*)$$

Nếu $k_n > 1$, dễ thấy

$$P(k_1, \dots, k_{n-2}, k_{n-1} + k_n - 1, 1) - P(k_1, \dots, k_{n-1}, k_n) = \frac{1000(k_n - 1)}{100 - \sum_{m=1}^{n-2} k_m} > 0.$$

Vậy để $P(k_1, \dots, k_{n-1}, k_n)$ đạt giá trị lớn nhất thì $k_n = 1$.

Tương tự với cách làm trên ta có thể chứng minh $k_i = 1$ với $i = 2, 3, \dots, n$.

Thật vậy, ta đã có $k_n = 1$, giả sử $k_i = 1$ với $i = m+1, m+2, \dots, n$. Ta sẽ chứng minh $k_m = 1$.

Nếu $k_m > 1$ thì

$$P\bigl(k_1, k_2, \dots, k_{m-2}, k_{m-1} + k_m - 1, \underbrace{1, \dots, 1}_{n-m+1}\bigr) - P\bigl(k_1, k_2, \dots, k_{m-2}, k_{m-1}, k_m, \underbrace{1, \dots, 1}_{n-m}\bigr) = \frac{1000(k_m - 1)}{100 - \sum_{j=1}^{m-2} k_j} > 0.$$

Vậy để $P(k_1, \dots, k_{n-1}, k_n)$ đạt lớn nhất thì $k_m = 1$.

Theo giả thiết quy nạp thì để $P(k_1, \dots, k_{n-1}, k_n)$ đạt lớn nhất thì $k_i = 1$ với $i = 2, 3, \dots, n$. Lúc này $k_1 = 101 - n$. Theo $(*)$ ta có

$$P(101 - n, \underbrace{1, 1, \dots, 1}_{n-1}) = 10(101 - n) + \sum_{i=2}^{n-1} \frac{1000}{n - i + 1} + 2000.$$

Thay $n$ bởi $n + 1$ ta được

$$\begin{aligned}
&P\bigl(101 - (n+1), \underbrace{1, 1, \dots, 1}_{n}\bigr) - P\bigl(101 - n, \underbrace{1, 1, \dots, 1}_{n-1}\bigr) \\
&= \left(10\bigl(101 - (n+1)\bigr) + \sum_{i=2}^{n} \frac{1000}{n - i + 2} + 2000\right) - \left(10(101 - n) + \sum_{i=2}^{n-1} \frac{1000}{n - i + 1} + 2000\right) \\
&= \left(10(100 - n) + \sum_{i=1}^{n-1} \frac{1000}{n - i + 1} + 2000\right) - \left(10(101 - n) + \sum_{i=2}^{n-1} \frac{1000}{n - i + 1} + 2000\right) \\
&= \frac{1000}{n} - 10 \ge 0 \quad (\text{do } n \le 100).
\end{aligned}$$

Như vậy, $P(k_1, \dots, k_{n-1}, k_n)$ đạt giá trị lớn nhất nếu $n = 100$ và $k_i = 1$, với $i = 1, 2, \dots, 100$. Nói cách khác, người chơi chính đạt số tiền thưởng lớn nhất nếu ở mỗi câu hỏi anh ta loại $1$ người cùng chơi và không sử dụng quyền giải thoát nào, đồng thời anh ta sử dụng quyền nhân đôi ở câu hỏi cuối cùng. Số tiền lớn nhất (bao gồm cả tiền thưởng khi loại $80$ người cùng chơi) là

$$10\,000\left(10 + \sum_{i=2}^{99} \frac{1000}{100 - i + 1} + 2000\right) + 2\,000\,000,$$

nghĩa là xấp xỉ $63.874.000$ (đồng).

Thật là một con số ấn tượng phải không các bạn. Hi vọng rằng sẽ có các bạn trẻ yêu toán tham gia và thành công trong chương trình *"Đấu trường 100"* với chiến thuật hợp lí để giành được số tiền thưởng lớn nhất của chương trình.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/385/photos/07-dau-truong-100.webp' | relative_url }}" alt="Minh họa Bài toán Đấu trường 100">
  <figcaption>Minh họa Bài toán Đấu trường 100</figcaption>
</figure>
