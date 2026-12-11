---
layout: thtt_article
title: "Xét các đường thẳng đi qua một điểm cố định"
slug: "02-xet-cac-duong-thang-di-qua-mot-diem-co-dinh"
section: "Dành cho Trung học cơ sở"
author: "Nguyễn Phước"
issue: 324
month: "06"
year: 2004
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/324/02-xet-cac-duong-thang-di-qua-mot-diem-co-dinh/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/324/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Trong bài toán chứng minh các đường thẳng đi qua một điểm cố định có những yếu tố thay đổi nên trước hết cần xác định rõ ba loại yếu tố: *cố định*, *không đổi* và *thay đổi*.

Để giải dạng toán này ta thường tiến hành theo ba bước:

- **Bước 1.** Xác định vị trí điểm cố định. Để làm điều này nên vẽ ba đường thẳng cần xét, nếu chúng đồng quy thì tìm cách xác định giao điểm chung, nếu chúng không đồng quy thì mọi đường thẳng đang xét cũng không đồng quy. Hơn nữa nếu vẽ đường thẳng tại các vị trí tới hạn (khi điểm động di chuyển đến đầu mút của đường) nhiều khi giúp ta xác định vị trí điểm cố định dễ dàng hơn.
- **Bước 2.** Dựa vào giả thiết để tìm mối quan hệ giữa điểm cố định (dự đoán) và các yếu tố khác của đề bài.
- **Bước 3.** Trình bày lời giải, trong đó chứng tỏ tính cố định của giao điểm của các đường thẳng đang xét.

Các bước giải sẽ được thấy rõ hơn qua các ví dụ dưới đây.

### Ví dụ 1

*Cho tam giác $ABC$. Trên cạnh $AB$ lấy điểm $M$ và trên cạnh $AC$ lấy điểm $N$ sao cho $BM = CN$. Chứng minh rằng đường trung trực của đoạn thẳng $MN$ luôn đi qua một điểm cố định khi $M, N$ thay đổi.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/324/figures/thcs-hinh-1-trung-truc-mn.svg' | relative_url }}" alt="Hình 1 — Đường trung trực của MN đi qua điểm cố định K">
  <figcaption>Hình 1</figcaption>
</figure>

**Cách giải.**

*Bước 1.* Không giảm tính tổng quát giả sử $AB \le AC$. Lấy hai điểm $M, N$ sao cho $BM = CN$ (h. 1). Đường trung trực $Qy$ của $MN$ cắt đường trung trực $Hx$ của $BC$ (khi cho $M$ trùng $B$ và $N$ trùng $C$) tại $K$. Cho $M$ trùng với $A$ thì $N$ đến vị trí điểm $D$ trên $AC$ mà $CD = AB$. Trung trực $Pt$ của $AD$ cần đi qua $K$.

*Bước 2.* Theo giả thiết có $BM = CN$, $KM = KN$ và $KB = KC$, suy ra $\triangle BMK = \triangle CNK$. Để chứng tỏ ba đường trung trực đồng quy tại điểm $K$ cần chứng minh $AK = DK$.

*Bước 3.* Với giả thiết như trên, $BM = CN$, $BK = CK$, $MK = NK$ ta có $\triangle BMK = \triangle CNK$. Suy ra $\widehat{BMK} = \widehat{CNK}$. Trên $AC$ lấy điểm $D$ sao cho $CD = BA$. Nối $KA$ và $KD$. Ta thấy $MK = NK$, $\widehat{AMK} = \widehat{DNK}$, $AM = DN$ nên $\triangle AMK = \triangle DNK$, suy ra $AK = DK$ hay điểm $K$ nằm trên đường trung trực $Pt$ của $AD$. Vì $K$ là giao điểm của hai đường trung trực cố định $Hx$ và $Pt$ nên $K$ cố định. Chú ý rằng vì $\widehat{ABK} = \widehat{ACK}$ nên $K$ là giao điểm của tia $Hx$ với đường tròn ngoại tiếp $\triangle ABC$.

### Ví dụ 2

*Cho góc vuông $BAx$ có $AB$ cố định và điểm $C$ chuyển động trên $Ax$. Đường tròn nội tiếp tam giác $ABC$ tiếp xúc với các cạnh $AC$ và $CB$ lần lượt tại $M$ và $N$. Chứng minh $MN$ đi qua một điểm cố định.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/324/figures/thcs-hinh-2-duong-tron-noi-tiep.svg' | relative_url }}" alt="Hình 2 — Đường thẳng MN đi qua trung điểm H của BD">
  <figcaption>Hình 2</figcaption>
</figure>

**Cách giải.**

*Bước 1.* Đường tròn tâm $O$ tiếp xúc với $AC, BC, AB$ lần lượt tại $M, N, P$ (h. 2). Xét $\triangle ABD$ vuông cân tại $A$, lúc đó tiếp điểm của $BD$ với đường tròn nội tiếp $\triangle ABD$ là trung điểm của $BD$ và là chân đường vuông góc kẻ từ $AO$ xuống $BD$. Thử một số trường hợp thấy $MN$ đi qua trung điểm của $BD$.

*Bước 2.* Các tia $AB, Ax$ cố định nên tâm các đường tròn nội tiếp $\triangle ABC$ nằm trên tia phân giác $AO$ của góc $BAx$. Giả sử $MN$ cắt tia $AO$ tại $H$. Do $M$ và $P$ đối xứng nhau qua $AO$ nên $\widehat{OPH} = \widehat{OMH}$. Mặt khác $OM = ON$ nên $\widehat{OMN} = \widehat{ONM}$. Ta cần chứng minh $AH \perp BH$, hay là các điểm $P, O, H, N, B$ đều nằm trên một đường tròn đường kính $BO$.

*Bước 3.* Với các giả thiết như trên ($MN$ cắt $AO$ tại $H$) ta có $\widehat{OPH} = \widehat{OMH} = \widehat{ONM}$ nên bốn điểm $P, O, N, H$ nằm trên một đường tròn. Đường tròn đường kính $BO$ đi qua $P, O, N$ nên xác định và đi qua $H$. Suy ra $\widehat{BHO} = 90^\circ$. Vì $\widehat{BAH} = 45^\circ$ nên $H$ là chân đường vuông góc kẻ từ $A$ đến $BD$ của $\triangle ABD$ vuông cân tại $A$. Do đó $H$ là điểm cố định.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/324/figures/thcs-hinh-3-pn-khong-dong-quy.svg' | relative_url }}" alt="Hình 3 — Kiểm tra các đường thẳng PN không cùng đi qua một điểm">
  <figcaption>Hình 3</figcaption>
</figure>

Từ ví dụ 2 xuất hiện câu hỏi: *Các đường thẳng $PN$ có thể đi qua một điểm cố định hay không?* Hãy thử xét một số trường hợp trên hình 3. Ta có $PN \perp OB$ nên $\widehat{APK} = \widehat{POB}$ mà $AP = MO = PO$ nên $\triangle AKP = \triangle PBO$, suy ra $AK = BP$. Khi cho điểm $C$ đến trùng với điểm $A$ thì các điểm $P, N$ đều trùng với $A$ và điểm $K$ đến vị trí $K_2$ sao cho $AK_2 = BA$, lúc đó đường thẳng $PN$ trùng với đường thẳng $K_2 A$. Khi cho tâm $O$ đến vị trí $O_1$ thì $K$ đến vị trí $K_1$ với $AK_1 = BP_1$. Ta thấy ba đường thẳng $K_2 A$, $KP$ và $K_1 P_1$ không đồng quy. Như vậy qua việc xét 3 đường thẳng trên ta có câu trả lời phủ định: *các đường thẳng đi qua hai tiếp điểm $P, N$ không cùng đi qua một điểm.*

### Bài tập tự luyện

Mời các bạn làm một số bài tập tự luyện sau:

**Bài 1.** Cho điểm $A$ chạy trên nửa đường tròn đường kính $BC$ cố định và $AD \perp BC$ tại $D$. Gọi $M, N$ lần lượt là tâm đường tròn nội tiếp các tam giác $ABD$ và $ACD$. Chứng minh rằng đường vuông góc với $MN$ kẻ từ $A$ luôn luôn đi qua một điểm cố định.

**Bài 2.** Cho tam giác $ABC$ với $BC$ cố định, $A$ chuyển động. Về phía ngoài tam giác $ABC$ dựng tam giác $ADB$ vuông cân tại $D$ và tam giác $AEC$ vuông cân tại $E$. Gọi $M$ là trung điểm của đoạn thẳng $DE$. Chứng minh rằng đường thẳng $AM$ luôn luôn đi qua một điểm cố định.
