---
layout: post
title: "Công thức xác suất toàn phần và công thức Bayes"
chapter: '57'
order: 2
lang: vi
categories:
- chapter57
lesson_type: required
excerpt: "Công thức xác suất toàn phần và công thức Bayes để cập nhật xác suất nguyên nhân khi đã biết kết quả quan sát trong y khoa và kĩ thuật."
---

Một xét nghiệm y tế báo kết quả **dương tính**. Liệu người đó có chắc chắn mắc bệnh không? Câu trả lời thường làm nhiều người bất ngờ nếu căn bệnh đó hiếm gặp trong cộng đồng! Để đảo ngược chiều suy luận từ **kết quả quan sát được** quay về **nguyên nhân ẩn phía sau**, toán học trao cho ta hai công cụ cực mạnh: **công thức xác suất toàn phần** và **công thức Bayes**.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- phát biểu và áp dụng **công thức xác suất toàn phần** cho hệ đầy đủ hai biến cố $B$ và $\overline{B}$ (hoặc nhiều hơn);
- phát biểu và vận dụng **công thức Bayes** để tính xác suất hậu nghiệm $P(B \mid A)$ khi đã biết $P(A \mid B)$;
- vẽ sơ đồ cây hai tầng để giải các bài toán thực tế về xét nghiệm y khoa, lọc thư rác và kiểm định chất lượng sản phẩm.

</div>

## Bài toán mở đầu

Một căn bệnh hiếm gặp chỉ ảnh hưởng đến $1\%$ dân số. Bác sĩ sử dụng một bộ xét nghiệm nhanh rất hiện đại: nếu người bệnh thực sự mắc bệnh, máy báo dương tính chính xác $95\%$ (độ nhạy $95\%$); nếu người khoẻ mạnh đi xét nghiệm, máy chỉ báo nhầm dương tính $4\%$ (dương tính giả $4\%$).

Một người đi kiểm tra ngẫu nhiên và nhận được tờ kết quả **dương tính**. Theo trực giác, nhiều người nghĩ khả năng mắc bệnh phải cỡ $95\%$ — nhưng thực tế xác suất người đó thực sự mắc bệnh lại chưa tới $20\%$!

Tại sao một bộ xét nghiệm chính xác tới $95\%$ lại có thể cho tỉ lệ mắc bệnh thực sự thấp như vậy khi bệnh hiếm?

**Câu hỏi:** Công thức xác suất toàn phần và công thức Bayes tính xác suất nguyên nhân dựa trên kết quả quan sát như thế nào?

## Trực giác và Khám phá

Để giải mã nghịch lí xét nghiệm ở trên, hãy tưởng tượng một nhóm $1000$ người đi xét nghiệm (tỉ lệ mắc bệnh $1\%$):
- Chỉ có **$10$ người** thực sự mắc bệnh ($1\%$). Với độ nhạy $95\%$, khoảng $9{,}5$ người trong nhóm này ra **dương tính thật**.
- Có tới **$990$ người** hoàn toàn khoẻ mạnh ($99\%$). Với tỉ lệ báo nhầm $4\%$, có tới $990 \times 4\% = \mathbf{39{,}6}$ **người** khoẻ mạnh vẫn nhận kết quả **dương tính giả**!

Tổng cộng có $9{,}5 + 39{,}6 = 49{,}1$ người nhận tờ kết quả dương tính, nhưng phần đông trong số họ lại đến từ nhóm khoẻ mạnh quá đông đảo! Tỉ lệ mắc bệnh thực sự trong số những người dương tính chỉ là $\dfrac{9{,}5}{49{,}1} \approx 19{,}35\%$!

Đó chính là cách hoạt động của **sơ đồ cây hai tầng**:
- **Tầng 1 (Nguyên nhân):** Tách không gian mẫu thành các nhánh rời nhau $B$ và $\overline{B}$.
- **Tầng 2 (Kết quả):** Từ mỗi nhánh nguyên nhân, chia tiếp theo kết quả $A$ (dương tính) hoặc $\overline{A}$ (âm tính).
- **Xác suất toàn phần $P(A)$:** Cộng tổng xác suất của mọi con đường dẫn tới kết quả $A$.
- **Công thức Bayes $P(B \mid A)$:** Lấy riêng xác suất của nhánh $B \to A$ chia cho tổng xác suất toàn phần $P(A)$!

Hãy kéo các thanh trượt độ nhạy (True Positive), dương tính giả (False Positive) và tỷ lệ mắc bệnh nền trong minh hoạ dưới đây để thấy trực quan sự thay đổi của xác suất Bayes trên $300$ người:

{% include interactive-frame.html path="interactives/chapter57/bayes-tree.html" title="Minh hoạ: Công thức Bayes với 300 người" description="Thay đổi độ nhạy, dương tính giả và tỉ lệ bệnh nền để tính xác suất mắc bệnh thực sự khi dương tính." height="450px" %}

<div class="reel-video-card" style="max-width:420px;margin:1.25rem auto;">
  <video controls playsinline preload="metadata" style="width:100%;border-radius:14px;background:#060914;box-shadow:0 10px 30px rgba(0,0,0,0.35);">
    <source src="{{ site.baseurl }}/public/videos/reels/mj-5702-total-prob-bayes.mp4" type="video/mp4">
    <track kind="subtitles" srclang="vi" label="Tiếng Việt" src="{{ site.baseurl }}/public/videos/reels/mj-5702-total-prob-bayes.vtt">
  </video>
</div>

## Định nghĩa và Kết quả chính

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Công thức xác suất toàn phần).** Cho hai biến cố $A$ và $B$ với $0 < P(B) < 1$. Khi đó:

$$P(A) = P(B)\cdot P(A \mid B) + P(\overline{B})\cdot P(A \mid \overline{B}).$$

*(Tổng quát cho $n$ biến cố xung khắc từng đôi $B_1, B_2, \dots, B_n$ phủ kín không gian mẫu: $P(A) = \sum_{i=1}^n P(B_i)\cdot P(A \mid B_i)$.)*
</div>

<div class="textbook-theorem" markdown="1">
**Định lí 2 (Công thức Bayes).** Cho hai biến cố $A$ và $B$ với $0 < P(B) < 1$ và $P(A) > 0$. Khi đó:

$$P(B \mid A) = \frac{P(B)\cdot P(A \mid B)}{P(A)} = \frac{P(B)\cdot P(A \mid B)}{P(B)\cdot P(A \mid B) + P(\overline{B})\cdot P(A \mid \overline{B})}.$$
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Hai lỗi sai hay mắc phải với công thức Bayes!**

1. **Bỏ qua xác suất nền $P(B)$ (Base Rate Fallacy):** Không bao giờ được đồng nhất $P(B \mid A)$ với $P(A \mid B)$. Xác suất nền $P(B)$ đóng vai trò trọng số quyết định; khi $P(B)$ rất nhỏ, dương tính giả từ $\overline{B}$ dễ lấn át dương tính thật từ $B$.
2. **Đặt sai biến cố nguyên nhân $B$ và kết quả $A$:** Hãy luôn đặt $B$ là biến cố xảy ra **trước** (dây chuyền sản xuất, tình trạng bệnh thật, loại hộp), còn $A$ là biến cố quan sát thấy **sau** (phế phẩm, kết quả xét nghiệm, màu bi rút được).
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Kiểm định sản phẩm từ hai dây chuyền).** Một nhà máy có hai dây chuyền I và II. Dây chuyền I sản xuất $60\%$ sản lượng với tỉ lệ phế phẩm $2\%$; dây chuyền II sản xuất $40\%$ sản lượng với tỉ lệ phế phẩm $5\%$. Lấy ngẫu nhiên $1$ sản phẩm từ kho chung.
1. Tính xác suất sản phẩm đó là phế phẩm.
2. Biết sản phẩm lấy ra là phế phẩm, tính xác suất nó do dây chuyền I sản xuất.

**Lời giải.**
Gọi $B$: "sản phẩm từ dây chuyền I" ($P(B) = 0{,}6$, $P(\overline{B}) = 0{,}4$) và $A$: "sản phẩm là phế phẩm" ($P(A \mid B) = 0{,}02$, $P(A \mid \overline{B}) = 0{,}05$).
1. Theo công thức xác suất toàn phần:
   $$P(A) = P(B)P(A \mid B) + P(\overline{B})P(A \mid \overline{B}) = 0{,}6\cdot 0{,}02 + 0{,}4\cdot 0{,}05 = 0{,}012 + 0{,}020 = 0{,}032.$$
2. Theo công thức Bayes:
   $$P(B \mid A) = \frac{P(B)P(A \mid B)}{P(A)} = \frac{0{,}012}{0{,}032} = \frac{3}{8} = 0{,}375 = 37{,}5\%.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Mở rộng cho 3 nguồn sản xuất).** Một phân xưởng có ba máy $A, B, C$ cùng sản xuất một loại linh kiện với tỉ lệ đóng góp sản lượng lần lượt là $50\%, 30\%, 20\%$. Tỉ lệ sản phẩm hỏng của ba máy lần lượt là $1\%, 2\%, 3\%$. Lấy ngẫu nhiên một linh kiện từ kho.
1. Tính xác suất linh kiện lấy ra bị hỏng.
2. Nếu linh kiện lấy ra bị hỏng, tính xác suất nó do máy $C$ sản xuất (làm tròn đến hàng phần nghìn).

**Lời giải.**
Gọi $H$ là biến cố "linh kiện bị hỏng". Ta có $P(A) = 0{,}5$, $P(B) = 0{,}3$, $P(C) = 0{,}2$ và $P(H \mid A) = 0{,}01$, $P(H \mid B) = 0{,}02$, $P(H \mid C) = 0{,}03$.
1. Xác suất toàn phần:
   $$P(H) = 0{,}5 \cdot 0{,}01 + 0{,}3 \cdot 0{,}02 + 0{,}2 \cdot 0{,}03 = 0{,}005 + 0{,}006 + 0{,}006 = 0{,}017.$$
2. Theo công thức Bayes:
   $$P(C \mid H) = \frac{0{,}2 \cdot 0{,}03}{0{,}017} = \frac{0{,}006}{0{,}017} = \frac{6}{17} \approx 0{,}353.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Bộ lọc thư rác email).** Trong hộp thư đến của một người dùng, có $20\%$ số email là thư rác (spam). Thống kê cho thấy $90\%$ thư rác có chứa từ *"khuyến mãi"*, trong khi chỉ có $5\%$ thư bình thường chứa từ này. Một email mới vừa tới có chứa từ *"khuyến mãi"*. Tính xác suất email đó là thư rác.

**Lời giải.**
Gọi $S$: "email là thư rác" ($P(S) = 0{,}2$, $P(\overline{S}) = 0{,}8$) và $K$: "email chứa từ khuyến mãi" ($P(K \mid S) = 0{,}9$, $P(K \mid \overline{S}) = 0{,}05$).
- Xác suất một email bất kì chứa từ *"khuyến mãi"*:
  $$P(K) = 0{,}2 \cdot 0{,}9 + 0{,}8 \cdot 0{,}05 = 0{,}18 + 0{,}04 = 0{,}22.$$
- Xác suất email đó là thư rác khi đã chứa từ *"khuyến mãi"*:
  $$P(S \mid K) = \frac{0{,}2 \cdot 0{,}9}{0{,}22} = \frac{0{,}18}{0{,}22} = \frac{9}{11} \approx 81{,}82\%.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Tung xúc xắc chọn hộp bi).** Có hai hộp bi: Hộp I có $4$ bi xanh, $6$ bi đỏ; Hộp II có $7$ bi xanh, $3$ bi đỏ. Gieo một con xúc xắc cân đối $1$ lần: nếu ra mặt $1$ hoặc $2$ chấm thì lấy ngẫu nhiên $1$ bi từ Hộp I; nếu ra mặt $3, 4, 5$ hoặc $6$ chấm thì lấy ngẫu nhiên $1$ bi từ Hộp II.
1. Tính xác suất lấy được bi xanh.
2. Biết rằng đã lấy được bi xanh, tính xác suất bi đó lấy từ Hộp I.

**Lời giải.**
Gọi $H_1$: "chọn Hộp I" ($P(H_1) = \dfrac{2}{6} = \dfrac{1}{3}$), $H_2 = \overline{H_1}$: "chọn Hộp II" ($P(H_2) = \dfrac{2}{3}$), và $X$: "lấy được bi xanh" ($P(X \mid H_1) = 0{,}4$, $P(X \mid H_2) = 0{,}7$).
1. Xác suất toàn phần:
   $$P(X) = \frac{1}{3} \cdot 0{,}4 + \frac{2}{3} \cdot 0{,}7 = \frac{0{,}4 + 1{,}4}{3} = \frac{1{,}8}{3} = 0{,}6.$$
2. Theo công thức Bayes:
   $$P(H_1 \mid X) = \frac{\dfrac{1}{3} \cdot 0{,}4}{0{,}6} = \frac{0{,}4}{1{,}8} = \frac{2}{9} \approx 0{,}222.$$
</div>

## Ứng dụng

- **Chẩn đoán y khoa và xét nghiệm sàng lọc:** Như bài toán mở đầu, bác sĩ dùng công thức Bayes để diễn giải kết quả xét nghiệm dương tính. Khi xét nghiệm lần $1$ dương tính (xác suất mắc bệnh tăng từ $1\%$ lên $19{,}35\%$), nếu xét nghiệm thêm lần $2$ độc lập và tiếp tục dương tính, xác suất hậu nghiệm $19{,}35\%$ trở thành xác suất tiền nghiệm mới và vọt lên rất cao!
- **Bộ lọc thư rác (Naive Bayes) và Trí tuệ nhân tạo:** Các hệ thống phân loại văn bản, phát hiện gian lận thẻ tín dụng hay nhận diện bệnh qua triệu chứng đều vận dụng trực tiếp công thức Bayes để liên tục cập nhật mức độ tin cậy khi có thêm bằng chứng mới.
- **Tìm kiếm cứu nạn trên biển:** Hải quân sử dụng thuật toán tìm kiếm Bayes (từng giúp tìm ra xác tàu ngầm USS Scorpion hay hộp đen máy bay) bằng cách chia mặt biển thành từng ô lưới, gán xác suất tiền nghiệm cho mỗi ô rồi cập nhật liên tục sau mỗi lượt rà soát không thấy kết quả.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa sơ đồ cây công thức xác suất toàn phần và Bayes]({{ site.baseurl }}/public/images/chapter57/ex_57_02_bayes_tree.svg)

Cho hai biến cố $A$ và $B$ với $P(B) = 0{,}4$, $P(A \mid B) = 0{,}7$ và $P(A \mid \overline{B}) = 0{,}2$. Tính $P(A)$ và $P(B \mid A)$.

<details markdown="1">
<summary>Đáp án</summary>

- $P(A) = P(B)P(A \mid B) + P(\overline{B})P(A \mid \overline{B}) = 0{,}4 \cdot 0{,}7 + 0{,}6 \cdot 0{,}2 = 0{,}28 + 0{,}12 = 0{,}4$.
- $P(B \mid A) = \dfrac{0{,}4 \cdot 0{,}7}{0{,}4} = 0{,}7$.

</details>

### Bậc 2: Hiểu khái niệm

Trong Ví dụ 1, dây chuyền I sản xuất $60\%$ sản lượng với tỉ lệ phế phẩm $2\%$, dây chuyền II sản xuất $40\%$ sản lượng với tỉ lệ phế phẩm $5\%$. Trước khi lấy sản phẩm, ta thấy dây chuyền I chiếm đa số ($60\%$), nhưng sau khi biết sản phẩm lấy ra là phế phẩm, xác suất nó thuộc về dây chuyền I lại giảm xuống chỉ còn $37{,}5\%$ ($< 50\%$). Giải thích vì sao lại có sự đảo chiều này.

<details markdown="1">
<summary>Đáp án</summary>

Vì dây chuyền II có tỉ lệ phế phẩm ($5\%$) cao gấp $2{,}5$ lần dây chuyền I ($2\%$). Dù sản lượng dây chuyền II ít hơn ($40\%$ so với $60\%$), tổng lượng phế phẩm do dây chuyền II tạo ra ($40\% \cdot 5\% = 2\%$) vẫn nhiều hơn lượng phế phẩm do dây chuyền I tạo ra ($60\% \cdot 2\% = 1{,}2\%$). Do đó khi gặp một phế phẩm, khả năng cao hơn là nó đến từ dây chuyền II ($62{,}5\%$).

</details>

### Bậc 3: Phân tích và Chứng minh

Từ công thức xác suất có điều kiện $P(AB) = P(B)P(A \mid B) = P(A)P(B \mid A)$ và tính chất hai biến cố xung khắc $AB \cup A\overline{B} = A$, hãy trình bày chứng minh đầy đủ cho cả **công thức xác suất toàn phần** và **công thức Bayes**.

<details markdown="1">
<summary>Đáp án</summary>

- Vì $B$ và $\overline{B}$ xung khắc và $B \cup \overline{B} = \Omega$, nên $A = (AB) \cup (A\overline{B})$, trong đó $AB$ và $A\overline{B}$ xung khắc nhau.
- Do đó $P(A) = P(AB) + P(A\overline{B})$. Áp dụng quy tắc nhân: $P(AB) = P(B)P(A \mid B)$ và $P(A\overline{B}) = P(\overline{B})P(A \mid \overline{B})$, ta thu được **công thức xác suất toàn phần**:
  $$P(A) = P(B)P(A \mid B) + P(\overline{B})P(A \mid \overline{B}).$$
- Với $P(A) > 0$, từ $P(B \mid A) = \dfrac{P(AB)}{P(A)}$ và $P(AB) = P(B)P(A \mid B)$, thay vào ta được **công thức Bayes**:
  $$P(B \mid A) = \frac{P(B)P(A \mid B)}{P(A)} = \frac{P(B)P(A \mid B)}{P(B)P(A \mid B) + P(\overline{B})P(A \mid \overline{B})}.$$

</details>

### Bậc 4: So sánh và Tư duy phản biện

Nếu một căn bệnh có tỉ lệ mắc trong cộng đồng là $1\%$ và bộ xét nghiệm có độ nhạy $95\%$, dương tính giả $4\%$ (Bài tập 3 ở dưới) cho kết quả dương tính lần 1 dẫn đến xác suất mắc bệnh $P_1 \approx 19{,}35\%$. Nếu người đó làm tiếp **lần xét nghiệm thứ hai độc lập** bằng một bộ kit cùng thông số và lại ra dương tính, thì xác suất mắc bệnh thực sự lúc này tăng lên khoảng bao nhiêu phần trăm?

<details markdown="1">
<summary>Đáp án</summary>

Lúc này xác suất nền mới là $P(B) \approx 0{,}1935$ ($P(\overline{B}) \approx 0{,}8065$). Áp dụng công thức Bayes cho lần xét nghiệm thứ hai:
$$P_2 = \frac{0{,}1935 \cdot 0{,}95}{0{,}1935 \cdot 0{,}95 + 0{,}8065 \cdot 0{,}04} = \frac{0{,}183825}{0{,}183825 + 0{,}03226} \approx \frac{0{,}1838}{0{,}2161} \approx 85{,}1\%.$$
Chỉ cần $2$ lần dương tính độc lập, xác suất mắc bệnh vọt từ $1\%$ lên $19{,}35\%$ rồi lên hơn $85\%$!

</details>

### Bậc 5: Khám phá mở rộng

Trong một vụ án giao thông ban đêm, có hai hãng taxi hoạt động trong thành phố: hãng Xanh chiếm $85\%$ số xe và hãng Đỏ chiếm $15\%$ số xe. Một nhân chứng khẳng định chiếc xe gây tai nạn màu Đỏ; qua kiểm tra điều kiện ánh sáng ban đêm, nhân chứng nhận dạng đúng màu xe với xác suất $80\%$ và nhìn nhầm màu kia với xác suất $20\%$. Hãy dùng công thức Bayes tính xác suất để chiếc xe gây tai nạn thực sự là xe hãng Đỏ — kết quả sẽ cho thấy vì sao toà án không bao giờ chỉ dựa vào một lời khai đơn lẻ mà bỏ qua tỉ lệ nền!

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Cho $P(B) = 0{,}3$, $P(A \mid B) = 0{,}8$ và $P(A \mid \overline{B}) = 0{,}2$. Tính $P(A)$.

<details markdown="1">
<summary>Đáp án</summary>

$P(A) = 0{,}3\cdot 0{,}8 + 0{,}7\cdot 0{,}2 = 0{,}24 + 0{,}14 = 0{,}38$.

</details>

**Bài tập 2 (Thông hiểu).** Tiếp tục dữ kiện Bài tập 1, tính $P(B \mid A)$ (làm tròn đến hàng phần nghìn).

<details markdown="1">
<summary>Đáp án</summary>

$P(B \mid A) = \frac{0{,}3\cdot 0{,}8}{0{,}38} = \frac{0{,}24}{0{,}38} = \frac{12}{19} \approx 0{,}632$.

</details>

**Bài tập 3 (Vận dụng).** Một căn bệnh hiếm gặp có tỷ lệ mắc trong cộng đồng là $1\%$. Bộ xét nghiệm có độ nhạy $95\%$ (nếu mắc bệnh thì $95\%$ ra dương tính) và tỷ lệ dương tính giả là $4\%$ (nếu không mắc bệnh vẫn có $4\%$ ra dương tính). Một người có kết quả dương tính; tính xác suất người đó thực sự mắc bệnh.

<details markdown="1">
<summary>Đáp án</summary>

Đặt $B$: "mắc bệnh" ($P(B) = 0{,}01; P(\overline{B}) = 0{,}99$), $A$: "dương tính".
- $P(A) = 0{,}01\cdot 0{,}95 + 0{,}99\cdot 0{,}04 = 0{,}0095 + 0{,}0396 = 0{,}0491$.
- $P(B \mid A) = \frac{0{,}0095}{0{,}0491} = \frac{95}{491} \approx 19{,}35\%$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- **Xác suất toàn phần:** $P(A) = P(B)\cdot P(A \mid B) + P(\overline{B})\cdot P(A \mid \overline{B})$.
- **Công thức Bayes:** $P(B \mid A) = \dfrac{P(B)\cdot P(A \mid B)}{P(A)}$.
- Luôn giữ lại **xác suất nền $P(B)$** khi đánh giá nguyên nhân từ kết quả quan sát được.

</div>
