---
layout: thtt_article
title: "Thêm một cách giải cho bài toán 5 điểm và một vài áp dụng"
slug: "them-mot-cach-giai-cho-bai-toan-5-diem-va-mot-vai-ap-dung"
section: "Dành cho Trung học Cơ sở"
author: "Nguyễn Văn Bản (GV THCS Thanh Yên, Điện Biên)"
issue: 583
month: 1
year: 2026
magazine_pages: "1–4"
pages: "1–4"
lang: vi
permalink: /thtt/583/them-mot-cach-giai-cho-bai-toan-5-diem-va-mot-vai-ap-dung/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/583/photos/sec-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học Cơ sở">
</figure>

Trong Tạp chí TH&TT số 558 (tháng 12 năm 2023) có đăng bài viết *"Một bài toán hình học hay và những vấn đề liên quan"* của tác giả Hoàng Đức Tân. Đây là bài viết hay và sâu sắc. Bài viết này đã thật sự ấn tượng với tôi và tôi đã dành sự quan tâm cho *"Bài toán 5 điểm"*. Trong bài viết, tác giả đã giới thiệu cách chứng minh bài toán này của Royce Peng và thực tình tôi muốn thử sức với bài toán này bởi vẻ đẹp gọn gàng của nó. Sau một khoảng thời gian, tôi đã tìm được lời giải cho nó. Bài viết này xin giới thiệu thêm một cách giải cho *"Bài toán 5 điểm"* mà theo quan điểm cá nhân tôi là rất gần gũi với các bạn học sinh THCS, cùng với đó là một vài áp dụng. Trước tiên ta xét bài toán sau:

**Bài toán 7 điểm.** *Cho 7 điểm nằm trong một tam giác có diện tích là $$S$$. Chứng minh rằng có 3 điểm trong số 7 điểm đã cho tạo thành một tam giác có diện tích nhỏ hơn hoặc bằng $$\dfrac{1}{4}S$$.*

**Lời giải.** Ta chia tam giác đã cho thành 3 phần như hình 1.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/583/figures/art01-fig01.svg' | relative_url }}" alt="Hình 1 — Chia tam giác ABC thành 3 phần">
  <figcaption>Hình 1</figcaption>
</figure>

Theo nguyên lí Dirichlet thì trong số 7 điểm đã cho nằm trong tam giác $$ABC$$ sẽ có 3 điểm cùng nằm trong một phần.

- Nếu 3 điểm đó cùng nằm trong một tam giác thì ta có ngay điều phải chứng minh.
- Nếu 3 điểm đó cùng nằm trong hình bình hành, ta cần chứng minh diện tích của tam giác tạo bởi 3 điểm đó nhỏ hơn hoặc bằng một nửa diện tích hình bình hành.

**Bài toán thu gọn:** *Cho 3 điểm $$M, N, P$$ nằm trong hình bình hành $$DEFB$$. Chứng minh rằng $$S_{MNP} \le \dfrac{1}{2}S_{DEFB}$$.*

Thật vậy:

- Ta xét trường hợp 3 điểm $$M, N, P$$ nằm trên các cạnh của hình bình hành $$DEFB$$, khi đó có các khả năng sau:
  - Nếu 3 điểm $$M, N, P$$ cùng nằm trên một cạnh thì có ngay điều phải chứng minh.
  - Nếu 3 điểm đó có hai điểm cùng nằm trên một cạnh (h.2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/583/figures/art01-fig02.svg' | relative_url }}" alt="Hình 2 — Hai điểm cùng nằm trên một cạnh hình bình hành">
  <figcaption>Hình 2</figcaption>
</figure>

Suy ra:

$$S_{MNP} = \frac{1}{2}PH \cdot MN \le \frac{1}{2}PH \cdot DE = \frac{1}{2}S_{DBFE} \quad (1) \text{ (đpcm)}.$$

  - Nếu 3 điểm nằm trên 3 cạnh của hình bình hành (h.3).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/583/figures/art01-fig03.svg' | relative_url }}" alt="Hình 3 — Ba điểm nằm trên ba cạnh hình bình hành">
  <figcaption>Hình 3</figcaption>
</figure>

Qua $$M$$ kẻ đường thẳng song song $$DE$$, cắt $$PN$$ và $$EF$$ lần lượt tại $$I, J$$. Khi đó, theo $$(1)$$ ta có:

$$S_{MPI} \le \frac{1}{2}S_{MBFJ}; \quad S_{MNI} \le \frac{1}{2}S_{MJED}$$

$$\Rightarrow S_{MPN} = S_{MPI} + S_{MNI} \le \frac{1}{2}S_{MBFJ} + \frac{1}{2}S_{MJED} = \frac{1}{2}S_{DBFE} \quad (2) \text{ (đpcm)}.$$

  - Khi $$M, N, P$$ lần lượt nằm trên 3 cạnh khác trong hình bình hành $$DEFB$$ thì việc chứng minh hoàn toàn tương tự.

- Trường hợp 3 điểm $$M, N, P$$ không nằm trên các cạnh của hình bình hành $$DEFB$$.
  - Nếu 3 điểm $$M, N, P$$ cùng nằm trong một tam giác – một nửa hình bình hành thì ta có ngay điều cần chứng minh.
  - Ta chỉ cần xét trường hợp trong 3 điểm $$M, N, P$$ có 2 điểm thuộc tam giác $$DEB$$, điểm còn lại thuộc tam giác $$BEF$$ (h.4).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/583/figures/art01-fig04.svg' | relative_url }}" alt="Hình 4 — Ba điểm nằm trong hình bình hành DEFB">
  <figcaption>Hình 4</figcaption>
</figure>

Ta kéo dài $$PM, PN$$ cắt các cạnh $$DB, DE$$ lần lượt tại $$M', N'$$. Nếu $$M', N'$$ cùng thuộc một cạnh của hình bình hành $$DEFB$$ thì theo $$(1)$$ ta có ngay điều cần chứng minh; nếu $$NP$$ cắt $$BF$$ tại $$P'$$ thì khi đó dễ thấy rằng $$S_{MNP} \le S_{M'N'P'} \le \dfrac{1}{2}S_{DEFB}$$ (theo $$(2)$$), từ đó ta có điều phải chứng minh và từ đó bài toán được chứng minh hoàn tất.

---

**Bài toán 5 điểm.** *Cho 5 điểm nằm trong một tam giác có diện tích là $$S$$. Chứng minh rằng có 3 điểm trong số 5 điểm đã cho tạo thành một tam giác có diện tích lớn nhất bằng $$\dfrac{1}{4}S$$.*

**Lời giải.** Ta chia tam giác đã cho thành 4 phần như hình 5 (với $$D, E, F$$ lần lượt là trung điểm của $$BC, CA, AB$$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/583/figures/art01-fig05.svg' | relative_url }}" alt="Hình 5 — Chia tam giác ABC thành 4 tam giác nhỏ">
  <figcaption>Hình 5</figcaption>
</figure>

Theo nguyên lí Dirichlet thì sẽ có ít nhất một phần chứa 2 điểm. Nếu 2 điểm hoặc 1 điểm đó nằm trong $$\triangle DEF$$ thì ta có ngay điều phải chứng minh (theo *bài toán 7 điểm*). Do vậy, ta chỉ cần xét trường hợp $$\triangle DEF$$ không chứa điểm nào.

Không mất tính tổng quát, giả sử $$\triangle BDF$$ chứa 2 điểm $$I, J$$ và 3 điểm còn lại nằm trong $$\triangle AEF, \triangle CED$$ (3 điểm cùng nằm trong một tam giác thì cũng có ngay điều phải chứng minh), khi đó ta chỉ cần xét điểm $$K$$ nằm trong $$\triangle AEF$$, điểm $$L$$ nằm trong $$\triangle CED$$. Lúc này, ta cần chứng minh một trong hai tam giác $$KIJ, LIJ$$ có diện tích nhỏ hơn hoặc bằng $$\dfrac{1}{4}S$$. Khi đó ta có:

- Với hai điểm $$I, J$$ nằm trong $$\triangle BDF$$ thì sẽ có 3 khả năng sau:
  - $$IJ$$ cắt hai đoạn $$BD, BF$$;
  - $$IJ$$ cắt hai đoạn $$BD, DF$$;
  - $$IJ$$ cắt hai đoạn $$FB, FD$$.

Ta có một số nhận xét sau (h.6):

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/583/figures/art01-fig06.svg' | relative_url }}" alt="Hình 6 — Nhận xét diện tích tam giác KIJ và LIJ">
  <figcaption>Hình 6</figcaption>
</figure>

- Diện tích $$\triangle KIJ$$ là lớn nhất khi $$K \equiv A$$ hoặc $$K \equiv E$$. Nếu $$K \equiv E$$ thì ta có ngay điều cần chứng minh (theo *bài toán 7 điểm*).
- Diện tích $$\triangle LIJ$$ là lớn nhất khi $$L \equiv C$$ hoặc $$L \equiv E$$. Nếu $$L \equiv E$$ thì ta có ngay điều cần chứng minh (theo *bài toán 7 điểm*).

Gọi $$X = BE \cap DF$$. Gọi $$H, M, N$$ lần lượt là hình chiếu của $$A, E, C$$ trên $$IJ$$. Khi đó ta xét các trường hợp sau:

- **$$IJ$$ cắt cạnh $$BD$$ và $$BF$$ lần lượt tại $$J'$$ và $$I'$$ (h.7):**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/583/figures/art01-fig07.svg' | relative_url }}" alt="Hình 7 — IJ cắt cạnh BD và BF">
  <figcaption>Hình 7</figcaption>
</figure>

Giả sử $$CN \ge EM \ge AH$$ thì dễ thấy ngay được diện tích $$\triangle KIJ$$ lớn nhất khi $$K \equiv E$$ mà diện tích $$\triangle EIJ$$ luôn nhỏ hơn hoặc bằng $$\dfrac{1}{4}S$$ (theo *bài toán 7 điểm*), suy ra điều phải chứng minh. Trường hợp $$CN \le EM \le AH$$ được chứng minh hoàn toàn tương tự.

- **$$IJ$$ cắt cạnh $$BD$$ và $$DF$$:**
  - *TH1:* Nếu $$I, J$$ thuộc đoạn $$BX$$ thì $$IJ \le BX = XE$$. Suy ra:

$$S_{CIJ} \le S_{BCX} \le \frac{1}{2}S_{CBE} = \frac{1}{4}S_{ABC}; \quad S_{AIJ} \le S_{ABX} \le \frac{1}{2}S_{ABE} = \frac{1}{4}S_{ABC} \quad (1).$$

  - *TH2:* $$IJ$$ cắt đoạn thẳng $$BD$$ và $$XD$$ lần lượt tại $$J'$$ và $$I'$$ (h.8).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/583/figures/art01-fig08.svg' | relative_url }}" alt="Hình 8 — IJ cắt đoạn BD và XD">
  <figcaption>Hình 8</figcaption>
</figure>

Gọi $$I'_1$$ là điểm đối xứng của $$I'$$ qua $$X$$. Qua $$I'_1$$ ta kẻ đường thẳng song song với $$IJ$$, cắt $$EF$$ tại $$J'_1$$. Vì $$BDEF$$ là hình bình hành nên $$J'_1$$ luôn thuộc đoạn $$EF$$ và dễ dàng suy ra $$I'J' = I'_1J'_1$$. Suy ra:

$$IJ \le I'J' = I'_1J'_1 \Rightarrow S_{CIJ} \le S_{CI'J'} \le S_{CI'_1J'_1} \le \frac{1}{4}S_{ABC} \quad (2)$$

(theo *bài toán 7 điểm*).

  - *TH3:* $$IJ$$ cắt đoạn $$BD$$ và $$XF$$ lần lượt tại $$J'$$ và $$I'$$. Hoàn toàn tương tự ta cũng suy ra được:

$$S_{AIJ} \le S_{AI'J'} \le S_{AI'_1J'_1} \le \frac{1}{4}S_{ABC} \quad (3)$$

(theo *Bài toán 7 điểm*). Từ $$(1)$$, $$(2)$$ và $$(3)$$ suy ra điều phải chứng minh.

- **$$IJ$$ cắt cạnh $$FB$$ và $$FD$$:**
  - *TH1:* Nếu $$I, J$$ thuộc đoạn $$BX$$ thì $$IJ \le BX = XE$$. Suy ra $$S_{CIJ} \le \dfrac{1}{4}S_{ABC}$$; $$S_{AIJ} \le \dfrac{1}{4}S_{ABC}$$ $$(1)$$.
  - *TH2:* $$IJ$$ cắt đoạn $$XD$$ và $$FB$$ lần lượt tại $$J'$$ và $$I'$$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/583/figures/art01-fig09.svg' | relative_url }}" alt="Hình 9 — IJ cắt đoạn XD và FB">
  <figcaption>Hình 9</figcaption>
</figure>

Gọi $$J'_1$$ là điểm đối xứng của $$J'$$ qua $$X$$. Qua $$J'_1$$ ta kẻ đường thẳng song song với $$IJ$$, cắt $$ED$$ tại $$I'_1$$, $$I'_1$$ luôn thuộc đoạn $$DE$$ và $$I'J' = I'_1J'_1$$ (h.9). Suy ra:

$$IJ \le I'J' = I'_1J'_1 \Rightarrow S_{CIJ} \le S_{CI'J'} \le S_{CI'_1J'_1} \le \frac{1}{4}S_{ABC} \quad (2)$$

(theo *bài toán 7 điểm*).

  - *TH3:* $$IJ$$ cắt đoạn $$FX$$ và $$FB$$ lần lượt tại $$J'$$ và $$I'$$. Hoàn toàn tương tự ta cũng suy ra được:

$$S_{AIJ} \le S_{AI'J'} \le S_{AI'_1J'_1} \le \frac{1}{4}S_{ABC} \quad (3)$$

(theo *bài toán 7 điểm*). Từ $$(1)$$, $$(2)$$ và $$(3)$$ suy ra điều phải chứng minh. Vậy *Bài toán 5 điểm* được chứng minh hoàn tất.

*Nhận xét:* Bài toán 5 điểm ở trên thật sự hay và thú vị, nó mạnh hơn nhiều khi ta áp dụng nguyên lí Dirichlet thuần túy. Nếu sử dụng các kết quả của bài toán này kết hợp với nguyên lí Dirichlet ta sẽ được một số bài toán tổ hợp hình học hay và khó!

## Một vài áp dụng

*Lưu ý:* Bằng thước thẳng và compa, ta có thể chia một đoạn thẳng cho trước thành nhiều đoạn thẳng bằng nhau.

**Bài toán 1.** *Cho 2025 điểm nằm trong hình bình hành có diện tích 2024 (đvdt). Chứng minh rằng trong số 2025 điểm đã cho, có 3 điểm tạo thành một tam giác có diện tích không lớn hơn 1 (đvdt).*

**Lời giải.** Chia hình bình hành đã cho thành 1012 hình bình hành nhỏ có diện tích bằng 2 (đvdt), bằng cách chia hai cạnh đối diện của hình bình hành đã cho thành 1012 đoạn thẳng bằng nhau.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/583/figures/art01-fig10.svg' | relative_url }}" alt="Hình vẽ Bài toán 1 — Chia hình bình hành thành 1012 phần">
</figure>

Vì $$2025 = 1012 \cdot 2 + 1$$ nên theo nguyên lí Dirichlet thì sẽ có ít nhất một hình bình hành trong 1012 hình bình hành vừa chia chứa ít nhất 3 điểm, theo cách chứng minh bài toán 7 điểm ở trên thì 3 điểm đó sẽ tạo thành một tam giác có diện tích không vượt quá một nửa diện tích của hình bình hành nhỏ tức là không vượt quá 1 (đvdt) (đpcm).

**Bài toán 2.** *Cho 8097 điểm nằm trong hình chữ nhật $$ABCD$$ có $$AB = 46\text{ cm}$$; $$BC = 44\text{ cm}$$. Chứng minh rằng trong số 8097 điểm đã cho luôn có 3 điểm tạo thành một tam giác có diện tích lớn nhất là $$\dfrac{1}{4}\text{ cm}^2$$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/583/figures/art01-fig11.svg' | relative_url }}" alt="Hình vẽ Bài toán 2 — Chia hình chữ nhật thành 2024 tam giác">
</figure>

Từ bài ra ta có: $$S_{ABCD} = 46 \cdot 44 = 2024\text{ (cm}^2\text{)}$$. Nối $$A$$ với $$C$$, ta được hai tam giác vuông $$ABC$$ và $$ADC$$. Trên $$AC$$ ta lấy 1011 điểm liên tiếp (khác $$A, C$$) để được 1012 đoạn thẳng liên tiếp bằng nhau. Nối $$D$$ và $$B$$ với 1011 điểm vừa lấy trên $$AC$$ khi đó ta được 2024 tam giác nhỏ có diện tích bằng nhau và bằng $$1\text{ cm}^2$$.

Vì $$8097 = 2024 \cdot 4 + 1$$ nên theo nguyên lí Dirichlet khi lấy 8097 điểm trong hình chữ nhật $$ABCD$$ (được chia thành 2024 tam giác) sẽ có ít nhất một hình tam giác chứa ít nhất 5 điểm. Theo *bài toán 5 điểm* ở trên thì sẽ có 3 điểm trong số 5 điểm đó tạo thành một tam giác có diện tích lớn nhất là $$\dfrac{1}{4}\text{ cm}^2$$.

**Bài toán 3.** *Cho 8101 điểm nằm trong ngũ giác đều $$ABCDE$$ có cạnh là $$a$$. Chứng minh rằng trong số 8101 điểm đã cho luôn có 3 điểm tạo thành một tam giác có diện tích nhỏ hơn $$\dfrac{7a^2}{32400}$$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/583/figures/art01-fig12.svg' | relative_url }}" alt="Hình vẽ Bài toán 3 — Chia ngũ giác đều ABCDE">
</figure>

Từ giả thiết của bài toán, ta dễ tính được diện tích của ngũ giác đều $$ABCDE$$ là:

$$S = \frac{5a^2}{4} \cdot \cot 36^\circ \approx \frac{5a^2}{4} \cdot 1{,}37638 < \frac{5a^2}{4} \cdot 1{,}4 = \frac{7a^2}{4}.$$

Chia mỗi cạnh của ngũ giác thành 405 đoạn thẳng nhỏ bằng nhau. Gọi $$O$$ là tâm của ngũ giác đều $$ABCDE$$, khi đó ta nối $$O$$ với mỗi đầu mút của các đoạn thẳng vừa chia, ta được $$5 \cdot 405 = 2025$$ tam giác (chung đỉnh $$O$$) có diện tích bằng nhau và bằng $$\dfrac{S}{2025}$$. Vì $$8101 = 2025 \cdot 4 + 1$$ nên theo nguyên lí Dirichlet khi lấy 8101 điểm trong ngũ giác đều $$ABCDE$$ (được chia thành 2025 tam giác) sẽ có ít nhất một tam giác chứa ít nhất 5 điểm.

Áp dụng *bài toán 5 điểm* ở trên thì sẽ có 3 điểm trong số 5 điểm thuộc tam giác đó tạo thành một tam giác có diện tích lớn nhất là:

$$\frac{1}{4} \cdot \frac{S}{2025} < \frac{1}{4} \cdot \frac{\dfrac{7a^2}{4}}{2025} = \frac{7a^2}{32400} \quad (\text{đpcm}).$$

*Lưu ý:* Việc kết hợp các bài toán trên với các kĩ thuật chia tách hình và nguyên lí Dirichlet ta sẽ có được nhiều bài toán hay và phức tạp hơn nữa.
