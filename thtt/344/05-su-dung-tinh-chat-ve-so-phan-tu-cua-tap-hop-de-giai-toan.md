---
layout: thtt_article
title: "Sử dụng tính chất về số phần tử của tập hợp để giải toán"
slug: "05-su-dung-tinh-chat-ve-so-phan-tu-cua-tap-hop-de-giai-toan"
section: "Phương pháp giải toán"
author: "Đỗ Thanh Hân (GV trường THPT chuyên Bạc Liêu)"
issue: 344
month: "02"
year: 2006
magazine_pages: "7–8"
pages: "7–8"
lang: vi
permalink: /thtt/344/05-su-dung-tinh-chat-ve-so-phan-tu-cua-tap-hop-de-giai-toan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/344/photos/banner-phuong-phap.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Trong kì thi chọn học sinh giỏi Quốc gia THPT (Bảng B) năm 2005, có một bài toán liên quan đến tính chất cơ bản của số phần tử của tập hợp mà không ít học sinh đã không giải được. Bài viết này trình bày một vài tính chất cơ bản về số phần tử của tập hợp hữu hạn và đưa ra lời giải một số bài toán áp dụng.

### I. Các tính chất cơ bản về số phần tử của tập hợp hữu hạn

*(Kí hiệu $|A|$ là số phần tử của tập hợp hữu hạn $A$).*

- **Tính chất 1.** Giả sử $A, B$ là hai tập hợp hữu hạn. Nếu $A \cap B = \varnothing$ thì $|A \cup B| = |A| + |B|$.
- **Tính chất 2.** Với hai tập hợp hữu hạn bất kì $A$ và $B$, ta luôn có $|A \cup B| = |A| + |B| - |A \cap B|$.
  - *Hệ quả 2.1.* Với $A, B$ hữu hạn bất kì, $|A \cup B| \le |A| + |B|$. Đẳng thức xảy ra khi $A \cap B = \varnothing$.
  - *Hệ quả 2.2.* Với ba tập hợp hữu hạn bất kì $A, B, C$:
    $$|A \cup B \cup C| = |A| + |B| + |C| - |A \cap B| - |B \cap C| - |C \cap A| + |A \cap B \cap C|.$$
- **Tính chất 3.** Giả sử $A, B$ là hai tập hợp hữu hạn. Nếu $B \subset A$ thì $|A \setminus B| = |A| - |B|$.
  - *Hệ quả 3.1.* Nếu $B \subset A$ thì $|B| \le |A|$.

### II. Một số bài toán áp dụng

**Bài toán 1.** *Trong một đề thi có ba câu: một câu về Số học, một câu về Giải tích, một câu về Hình học. Trong 60 thí sinh dự thi, có 48 thí sinh giải được câu Số học, 40 thí sinh giải được câu Giải tích, 32 thí sinh giải được câu Hình học. Có 57 thí sinh giải được câu Số học hoặc Giải tích, 50 thí sinh giải được câu Giải tích hoặc Hình học, 25 thí sinh giải được cả hai câu Số học và Hình học, 15 thí sinh giải được cả ba câu. Hỏi có bao nhiêu thí sinh không giải được câu nào?*

**Lời giải.** Kí hiệu $T$ là tập tất cả các thí sinh; $A, B, C$ lần lượt là tập thí sinh giải được câu Số học, Giải tích, Hình học. Theo tính chất 2:

$$|A \cap B| = |A| + |B| - |A \cup B| = 48 + 40 - 57 = 31; \qquad |B \cap C| = |B| + |C| - |B \cup C| = 40 + 32 - 50 = 22.$$

Suy ra:

$$|A \cup B \cup C| = |A| + |B| + |C| - |A \cap B| - |B \cap C| - |C \cap A| + |A \cap B \cap C| = 48 + 40 + 32 - 31 - 22 - 25 + 15 = 57.$$

Do $(A \cup B \cup C) \subset T$, số thí sinh không giải được câu nào là $|T \setminus (A \cup B \cup C)| = 60 - 57 = 3$.

**Bài toán 2.** *Khi điều tra kết quả học tập các môn Toán, Lí, Hóa của một lớp có 45 học sinh, người ta nhận thấy: có 19 học sinh không giỏi môn nào, 18 học sinh giỏi Toán, 17 học sinh giỏi Lí, 13 học sinh giỏi Hóa, 10 học sinh giỏi hai môn Toán và Lí, 9 học sinh giỏi hai môn Lí và Hóa, 10 học sinh giỏi hai môn Toán và Hóa. Hỏi có bao nhiêu học sinh giỏi cả ba môn?*

**Lời giải.** Số học sinh giỏi ít nhất một môn là $|A \cup B \cup C| = 45 - 19 = 26$. Từ hệ quả 2.2 suy ra số học sinh giỏi cả ba môn là:

$$|A \cap B \cap C| = 26 - 18 - 17 - 13 + 10 + 9 + 10 = 7.$$

**Bài toán 3** *(Đề thi HSG Quốc gia THPT Bảng B – 2005).* *Tìm hiểu kết quả học tập ở một lớp học, người ta thấy:*
- *Hơn $\dfrac{2}{3}$ số học sinh đạt điểm giỏi ở môn Toán cũng đồng thời đạt điểm giỏi ở môn Vật lí;*
- *Hơn $\dfrac{2}{3}$ số học sinh đạt điểm giỏi ở môn Vật lí cũng đồng thời đạt điểm giỏi ở môn Văn;*
- *Hơn $\dfrac{2}{3}$ số học sinh đạt điểm giỏi ở môn Văn cũng đồng thời đạt điểm giỏi ở môn Lịch sử;*
- *Hơn $\dfrac{2}{3}$ số học sinh đạt điểm giỏi ở môn Lịch sử cũng đồng thời đạt điểm giỏi ở môn Toán.*

*Chứng minh rằng trong lớp học nói trên có ít nhất một học sinh đạt điểm giỏi ở cả bốn môn Toán, Vật lí, Văn và Lịch sử.*

**Lời giải.** Kí hiệu $T, L, V, S$ lần lượt là tập hợp các học sinh giỏi Toán, Vật lí, Văn, Lịch sử. Theo đề bài:

$$|T \cap L| > \frac{2}{3}|T|, \qquad |L \cap V| > \frac{2}{3}|L|, \qquad |V \cap S| > \frac{2}{3}|V|, \qquad |S \cap T| > \frac{2}{3}|S| \qquad (*).$$

Giả sử phản chứng không có học sinh nào giỏi cả bốn môn; khi đó $T \cap V = \varnothing$ hoặc $L \cap S = \varnothing$.

- Nếu $T \cap V = \varnothing$ thì $(T \cap L) \cap (L \cap V) = \varnothing$ và $(T \cap S) \cap (S \cap V) = \varnothing$. Mà $(T \cap L) \cup (L \cap V) \subset L$ và $(T \cap S) \cup (S \cap V) \subset S$, nên:

$$|T \cap L| + |L \cap V| + |T \cap S| + |S \cap V| \le |L| + |S| \qquad (1).$$

Mặt khác, cộng bốn bất đẳng thức ở (*):

$$|T \cap L| + |L \cap V| + |T \cap S| + |S \cap V| > \frac{2}{3}(|T| + |L| + |V| + |S|)$$

$$= \frac{1}{3}\left(|T \cup L| + |T \cap L| + |T \cup S| + |T \cap S| + |L \cup V| + |L \cap V| + |S \cup V| + |S \cap V|\right).$$

Suy ra:

$$2(|T \cap L| + |L \cap V| + |V \cap S| + |S \cap T|) > |T \cup L| + |T \cup S| + |L \cup V| + |S \cup V| \ge |L| + |S| + |L| + |S|,$$

tức là $|T \cap L| + |L \cap V| + |T \cap S| + |S \cap V| > |L| + |S|$ (2), mâu thuẫn với (1).
- Nếu $L \cap S = \varnothing$, lập luận tương tự cũng dẫn đến mâu thuẫn. Bài toán được chứng minh.

### Bài tập tự luyện

**Bài 1.** Một lớp học có 42 học sinh. Biết rằng trong lớp có 26 học sinh giỏi Toán, 24 học sinh giỏi Hóa, 21 học sinh giỏi Sinh, 32 học sinh giỏi Toán hoặc Sinh, 35 học sinh giỏi Toán hoặc Hóa, 32 học sinh giỏi Hóa hoặc Sinh, 11 học sinh giỏi cả ba môn. Hỏi: a) Có bao nhiêu học sinh chỉ giỏi một môn? b) Có bao nhiêu học sinh không giỏi môn nào?

**Bài 2.** Trong kì thi tuyển sinh vào một trường Đại học, người ta nhận thấy: có 58 thí sinh được điểm 10 Toán, 47 thí sinh được điểm 10 Lí, 42 thí sinh được điểm 10 Hóa, 87 thí sinh được điểm 10 Toán hoặc Lí, 76 thí sinh được điểm 10 Lí hoặc Hóa, 82 thí sinh được điểm 10 Toán hoặc Hóa, có 5 thí sinh được điểm 10 cả ba môn. Hỏi: a) Có bao nhiêu thí sinh được ít nhất một điểm 10? b) Có bao nhiêu thí sinh chỉ được đúng một điểm 10?
