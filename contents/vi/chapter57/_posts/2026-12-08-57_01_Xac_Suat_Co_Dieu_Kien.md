---
layout: post
title: "Xác suất có điều kiện"
chapter: '57'
order: 1
lang: vi
categories:
- chapter57
lesson_type: required
excerpt: "Định nghĩa xác suất có điều kiện P(A|B), sơ đồ cây và quy tắc nhân xác suất cho hai biến cố phụ thuộc."
---

Khi biết trước một thông tin mới — chẳng hạn *"trời đã kéo mây đen"* hoặc *"viên bi rút ra lần đầu có màu xanh"* — không gian mẫu lập tức thu hẹp lại và xác suất xảy ra biến cố $A$ cũng thay đổi theo. Đó chính là bản chất của **xác suất có điều kiện** $P(A \mid B)$.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- hiểu ý nghĩa thu hẹp không gian mẫu và tính được **xác suất có điều kiện** $P(A \mid B)$ theo định nghĩa, bảng $2 \times 2$ hoặc **sơ đồ cây**;
- vận dụng thành thạo **công thức nhân xác suất**: $P(AB) = P(B)\cdot P(A \mid B)$;
- nhận biết và kiểm chứng **hai biến cố độc lập** qua điều kiện $P(A \mid B) = P(A)$ (hoặc $P(AB) = P(A)\cdot P(B)$).

</div>

## Bài toán mở đầu

Trong một lớp học có $40$ học sinh gồm $25$ bạn thích môn Toán, $20$ bạn thích môn Vật lí và $10$ bạn thích cả hai môn. Chọn ngẫu nhiên một học sinh trong lớp. Nếu chưa biết thông tin gì thêm, xác suất để bạn đó thích Vật lí là $\dfrac{20}{40} = 50\%$. Nhưng giả sử bạn đã nghe người đó nói *"Mình rất thích môn Toán!"* — khi đó tỉ lệ bạn này cũng thích Vật lí có còn là $50\%$ nữa không?

Tại sao thông tin phụ "đã xảy ra biến cố $B$" lại làm thay đổi xác suất của biến cố $A$?

**Câu hỏi:** Xác suất có điều kiện $P(A \mid B)$ được định nghĩa như thế nào, và làm sao dùng sơ đồ cây để tính xác suất của chuỗi nhiều biến cố liên tiếp?

## Trực giác và Khám phá

Bí mật của xác suất có điều kiện nằm ở một cụm từ duy nhất: **thu hẹp không gian mẫu**.

Ban đầu, ta xét toàn bộ không gian mẫu $\Omega$ gồm $n(\Omega)$ kết quả đồng khả năng. Khi biến cố $B$ chắc chắn **đã xảy ra**, mọi kết quả nằm ngoài $B$ bị loại bỏ hoàn toàn; tập hợp $B$ trở thành **không gian mẫu mới**! Trong không gian mẫu mới $B$ đó, những kết quả làm cho biến cố $A$ xảy ra chính là phần giao $AB = A \cap B$.

Do đó, tỉ lệ xảy ra $A$ khi biết $B$ đã xảy ra bằng:

$$P(A \mid B) = \frac{n(AB)}{n(B)} = \frac{\dfrac{n(AB)}{n(\Omega)}}{\dfrac{n(B)}{n(\Omega)}} = \frac{P(AB)}{P(B)}.$$

Còn khi một phép thử gồm nhiều bước liên tiếp (như rút bi không hoàn lại), **sơ đồ cây** giúp ta theo dõi từng bước: xác suất ở nhánh thứ hai chính là xác suất có điều kiện $P(B \mid A)$, và xác suất đi hết một con đường từ gốc tới ngọn bằng tích các xác suất ghi dọc trên các nhánh của con đường đó!

<div class="reel-video-card" style="max-width:420px;margin:1.25rem auto;">
  <video controls playsinline preload="metadata" style="width:100%;border-radius:14px;background:#060914;box-shadow:0 10px 30px rgba(0,0,0,0.35);">
    <source src="{{ site.baseurl }}/public/videos/reels/mj-5701-conditional-probability.mp4" type="video/mp4">
    <track kind="subtitles" srclang="vi" label="Tiếng Việt" src="{{ site.baseurl }}/public/videos/reels/mj-5701-conditional-probability.vtt">
  </video>
</div>

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Xác suất có điều kiện).** Cho hai biến cố $A$ và $B$ với $P(B) > 0$. **Xác suất của biến cố $A$ với điều kiện biến cố $B$ đã xảy ra**, kí hiệu là $P(A \mid B)$, được xác định bởi:

$$P(A \mid B) = \frac{P(AB)}{P(B)}.$$

Khi các kết quả của phép thử là đồng khả năng, ta có thể tính trực tiếp: $P(A \mid B) = \dfrac{n(AB)}{n(B)}$.
</div>

<div class="textbook-theorem" markdown="1">
**Quy tắc 1 (Công thức nhân xác suất).** Với hai biến cố $A, B$ bất kì có $P(A) > 0, P(B) > 0$:

$$P(AB) = P(B)\cdot P(A \mid B) = P(A)\cdot P(B \mid A).$$
</div>

<div class="textbook-statement" markdown="1">
**Sơ đồ cây và tính độc lập của hai biến cố:**

- Trên **sơ đồ cây**, xác suất của biến cố giao dọc theo một nhánh bằng tích các xác suất thành phần trên nhánh đó.
- Hai biến cố $A$ và $B$ **độc lập** khi và chỉ khi việc $B$ xảy ra không làm thay đổi xác suất của $A$:
  $$P(A \mid B) = P(A) \iff P(AB) = P(A)\cdot P(B).$$
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Hai lỗi sai rất hay mắc phải!**

1. **Nhầm $P(A \mid B)$ với $P(B \mid A)$:** $P(\text{Sốt} \mid \text{Cảm cúm})$ rất cao, nhưng $P(\text{Cảm cúm} \mid \text{Sốt})$ lại thấp hơn nhiều vì còn nhiều bệnh khác gây sốt! Luôn đọc kĩ phần **sau dấu gạch đứng $\mid$** để biết đâu là **điều kiện đã cho** (làm mẫu số)!
2. **Nhầm rút có hoàn lại và không hoàn lại:** Khi rút **không hoàn lại**, số phần tử ở bước sau giảm đi $1$ (mẫu số giảm, và tử số cũng giảm nếu rút trúng loại đó). Nếu quên giảm, xác suất sẽ sai lệch!
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Rút bi không hoàn lại bằng quy tắc nhân).** Một hộp có $6$ bi xanh và $4$ bi đỏ. Rút ngẫu nhiên lần lượt $2$ bi **không hoàn lại**. Tính xác suất để cả $2$ bi đều màu xanh.

**Lời giải.**
- Gọi $A$: "bi thứ nhất màu xanh", $B$: "bi thứ hai màu xanh".
- Xác suất bi thứ nhất xanh: $P(A) = \dfrac{6}{10} = \dfrac{3}{5}$.
- Khi $A$ đã xảy ra, trong hộp còn $5$ bi xanh và $4$ bi đỏ ($9$ bi), nên xác suất bi thứ hai xanh là:
  $$P(B \mid A) = \frac{5}{9}.$$
- Áp dụng công thức nhân xác suất:
  $$P(AB) = P(A)\cdot P(B \mid A) = \frac{3}{5}\cdot \frac{5}{9} = \frac{1}{3}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Bài toán mở đầu — Thu hẹp không gian mẫu).** Trong một lớp học gồm $40$ học sinh có $25$ bạn thích Toán, $20$ bạn thích Vật lí và $10$ bạn thích cả hai môn. Chọn ngẫu nhiên một học sinh. Biết bạn đó thích Toán, tính xác suất để bạn đó cũng thích Vật lí.

**Lời giải.**
- Gọi $T$: "học sinh thích Toán", $L$: "học sinh thích Vật lí".
- Theo giả thiết, $n(T) = 25$ và $n(LT) = 10$.
- Áp dụng công thức xác suất có điều kiện:
  $$P(L \mid T) = \frac{n(LT)}{n(T)} = \frac{10}{25} = 0{,}4 = 40\%.$$
  *(Nhận xét: $P(L) = 0{,}5$ giảm xuống còn $P(L \mid T) = 0{,}4$, chứng tỏ hai biến cố $T$ và $L$ không độc lập.)*
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Kiểm tra tính độc lập và tính $P(A \cup B)$).** Cho hai biến cố $A$ và $B$ có $P(A) = 0{,}6$, $P(B) = 0{,}5$ và $P(AB) = 0{,}3$.
1. Tính $P(A \mid B)$ và cho biết $A, B$ có độc lập không.
2. Tính $P(A \cup B)$.

**Lời giải.**
1. Ta có $P(A \mid B) = \dfrac{P(AB)}{P(B)} = \dfrac{0{,}3}{0{,}5} = 0{,}6$.
   Vì $P(A \mid B) = 0{,}6 = P(A)$ nên $A$ và $B$ là **hai biến cố độc lập**.
2. Theo công thức cộng xác suất:
   $$P(A \cup B) = P(A) + P(B) - P(AB) = 0{,}6 + 0{,}5 - 0{,}3 = 0{,}8.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Đọc xác suất có điều kiện từ bảng thống kê $2 \times 2$).** Khảo sát $100$ sinh viên về việc đeo kính cho bảng số liệu sau:

| Giới tính | Đeo kính ($K$) | Không đeo kính ($\overline{K}$) | Tổng |
| :--- | :--- | :--- | :--- |
| Nữ ($N$) | $45$ | $15$ | $60$ |
| Nam ($\overline{N}$) | $20$ | $20$ | $40$ |
| **Tổng** | **$65$** | **$35$** | **$100$** |

Chọn ngẫu nhiên $1$ sinh viên. Tính $P(K \mid N)$ và $P(N \mid K)$.

**Lời giải.**
- $P(K \mid N)$ (xác suất đeo kính biết là nữ): thu hẹp về hàng Nữ ($60$ người), trong đó có $45$ bạn đeo kính:
  $$P(K \mid N) = \frac{45}{60} = 0{,}75.$$
- $P(N \mid K)$ (xác suất là nữ biết bạn đó đeo kính): thu hẹp về cột Đeo kính ($65$ người), trong đó có $45$ bạn nữ:
  $$P(N \mid K) = \frac{45}{65} = \frac{9}{13} \approx 0{,}692.$$
</div>

## Ứng dụng

- **Dự báo thời tiết và mô hình ngôn ngữ (AI):** Khi điện thoại gợi ý từ tiếp theo lúc bạn gõ tin nhắn, mô hình AI thực chất đang tính $P(\text{từ tiếp theo} \mid \text{những từ vừa gõ})$. Càng có nhiều ngữ cảnh điều kiện phía sau dấu gạch đứng, dự đoán càng chính xác!
- **Thẩm định rủi ro bảo hiểm và tín dụng ngân hàng:** Thay vì dùng tỉ lệ tai nạn chung cho mọi tài xế, công ty bảo hiểm tính $P(\text{Tai nạn} \mid \text{Tuổi } < 25, \text{ Lịch sử vi phạm})$ để định mức phí công bằng cho từng nhóm khách hàng.
- **Kiểm soát chất lượng dây chuyền:** Khi một lô hàng được lấy mẫu kiểm tra liên tiếp không hoàn lại, xác suất lấy được sản phẩm lỗi ở lần thứ hai phụ thuộc trực tiếp vào kết quả lần lấy đầu tiên theo sơ đồ cây.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa xác suất có điều kiện bằng biểu đồ Venn]({{ site.baseurl }}/public/images/chapter57/ex_57_01_cond_prob.svg)

Cho hai biến cố $A$ và $B$ biết $P(A) = 0{,}4$, $P(B) = 0{,}5$ và $P(B \mid A) = 0{,}75$. Tính $P(AB)$ và $P(A \mid B)$.

<details markdown="1">
<summary>Đáp án</summary>

- Theo công thức nhân: $P(AB) = P(A)\cdot P(B \mid A) = 0{,}4 \cdot 0{,}75 = 0{,}3$.
- Suy ra: $P(A \mid B) = \dfrac{P(AB)}{P(B)} = \dfrac{0{,}3}{0{,}5} = 0{,}6$.

</details>

### Bậc 2: Hiểu khái niệm

Một hộp có $3$ thẻ xanh và $2$ thẻ vàng. Rút lần lượt $2$ thẻ **có hoàn lại** (rút thẻ thứ nhất, xem màu rồi bỏ lại vào hộp trước khi rút thẻ thứ hai). Gọi $A$ là biến cố "thẻ thứ nhất màu xanh", $B$ là biến cố "thẻ thứ hai màu vàng". Hỏi $A$ và $B$ có độc lập không? Tính $P(B \mid A)$ và $P(AB)$.

<details markdown="1">
<summary>Đáp án</summary>

- Vì rút **có hoàn lại**, trạng thái hộp trước lần rút thứ hai vẫn nguyên vẹn như ban đầu ($3$ xanh, $2$ vàng), nên kết quả lần rút thứ nhất không ảnh hưởng đến lần rút thứ hai: $A$ và $B$ **độc lập**.
- $P(B \mid A) = P(B) = \dfrac{2}{5} = 0{,}4$.
- $P(AB) = P(A)\cdot P(B) = \dfrac{3}{5} \cdot \dfrac{2}{5} = \dfrac{6}{25} = 0{,}24$.

</details>

### Bậc 3: Phân tích và Chứng minh

Cho hai biến cố $A$ và $B$ với $0 < P(B) < 1$. Chứng minh rằng:

$$P(\overline{A} \mid B) = 1 - P(A \mid B).$$

<details markdown="1">
<summary>Đáp án</summary>

Vì $AB$ và $\overline{A}B$ là hai biến cố **xung khắc** và hợp của chúng là $B$ ($AB \cup \overline{A}B = B$), nên:
$$P(AB) + P(\overline{A}B) = P(B).$$
Chia cả hai vế cho $P(B) > 0$:
$$\frac{P(AB)}{P(B)} + \frac{P(\overline{A}B)}{P(B)} = 1 \implies P(A \mid B) + P(\overline{A} \mid B) = 1 \implies P(\overline{A} \mid B) = 1 - P(A \mid B).$$

</details>

### Bậc 4: So sánh và Tư duy phản biện

Phân biệt hai khái niệm rất dễ nhầm: **hai biến cố xung khắc** ($AB = \varnothing$) và **hai biến cố độc lập** ($P(AB) = P(A)\cdot P(B)$). Nếu $A$ và $B$ đều có xác suất dương ($P(A) > 0, P(B) > 0$) và chúng **xung khắc**, liệu chúng có thể **độc lập** được không? Giải thích bằng $P(A \mid B)$.

<details markdown="1">
<summary>Đáp án</summary>

**Không thể!** Nếu $A$ và $B$ xung khắc ($AB = \varnothing$) thì $P(AB) = 0$, dẫn đến:
$$P(A \mid B) = \frac{P(AB)}{P(B)} = 0 \ne P(A) \quad (\text{do } P(A) > 0).$$
Nói cách khác, khi biết $B$ đã xảy ra, ta biết **chắc chắn** $A$ không thể xảy ra ($P(A \mid B) = 0$), tức là $B$ ảnh hưởng cực mạnh đến $A$ — hoàn toàn trái ngược với tính độc lập!

</details>

### Bậc 5: Khám phá mở rộng

Trong trò chơi truyền hình kinh điển *Monty Hall*: có $3$ cánh cửa đóng kín, sau $1$ cánh cửa có ô tô và sau $2$ cánh cửa còn lại là dê. Bạn chọn cửa số $1$. Người dẫn chương trình (biết rõ sau mỗi cửa có gì) mở cửa số $3$ cho thấy một con dê, rồi hỏi bạn có muốn **đổi sang cửa số $2$** không. Hãy thử vẽ sơ đồ cây hoặc tính xác suất có điều kiện $P(\text{Xe ở cửa 2} \mid \text{MC mở cửa 3 có dê})$ để khám phá xem giữ nguyên hay đổi cửa có lợi hơn!

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Cho $P(B) = 0{,}5$ và $P(AB) = 0{,}2$. Tính $P(A \mid B)$.

<details markdown="1">
<summary>Đáp án</summary>

$P(A \mid B) = \frac{P(AB)}{P(B)} = \frac{0{,}2}{0{,}5} = 0{,}4$.

</details>

**Bài tập 2 (Thông hiểu).** Gieo một con xúc xắc cân đối $1$ lần. Biết kết quả là số chẵn, tính xác suất để số chấm xuất hiện lớn hơn $3$.

<details markdown="1">
<summary>Đáp án</summary>

Không gian mẫu thu gọn khi biết số chẵn là $B = \{2, 4, 6\}$ ($n(B) = 3$).
Các số lớn hơn $3$ trong $B$ là $\{4, 6\}$ ($n(AB) = 2$).
Vậy $P(A \mid B) = \frac{2}{3}$.

</details>

**Bài tập 3 (Vận dụng).** Một lô hàng có $12$ sản phẩm, trong đó có $3$ phế phẩm. Lấy ngẫu nhiên lần lượt $2$ sản phẩm không hoàn lại để kiểm tra. Tính xác suất để sản phẩm thứ nhất tốt và sản phẩm thứ hai là phế phẩm.

<details markdown="1">
<summary>Đáp án</summary>

- Xác suất sản phẩm thứ nhất tốt: $P(T_1) = \frac{9}{12} = \frac{3}{4}$.
- Sau khi lấy $1$ sản phẩm tốt, còn $11$ sản phẩm với $3$ phế phẩm, nên $P(P_2 \mid T_1) = \frac{3}{11}$.
- Xác suất cần tìm: $P(T_1 P_2) = \frac{3}{4}\cdot \frac{3}{11} = \frac{9}{44}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- **Xác suất có điều kiện:** $P(A \mid B) = \dfrac{P(AB)}{P(B)}$ (với $P(B) > 0$).
- **Quy tắc nhân xác suất:** $P(AB) = P(B)\cdot P(A \mid B) = P(A)\cdot P(B \mid A)$.
- **Độc lập:** $A$ và $B$ độc lập $\iff P(A \mid B) = P(A) \iff P(AB) = P(A)\cdot P(B)$.

</div>
